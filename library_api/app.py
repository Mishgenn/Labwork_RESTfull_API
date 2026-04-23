from flask import Flask, jsonify, request
from database import db
from models import Author, Book

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///library.db'

db.init_app(app)

with app.app_context():
    db.create_all()

@app.route('/api/authors', methods = ['GET'])
def get_authors():
    authors_list = Author.query.all()
    result = []
    for a in authors_list:
        result.append(a.to_dict())  

    return jsonify({'list': result}), 200


@app.route('/api/authors/<int:author_id>', methods =['GET'])
def get_author(author_id):
    author = Author.query.get(author_id)
    if author is None:
        return jsonify({'status': 404, 'reason': 'Author not found'}), 404
    return jsonify({'author': author.to_dict()}),  200


@app.route('/api/authors', methods = ['POST'])
def create_author():
    data = request.get_json()
    if data is None:
        return jsonify({'status': 400, 'reason': 'No data provided'}), 400

    name = data.get('name')
    birth_year = data.get('birth_year')
    country = data.get('country')



    if not name or not country or birth_year is None:
        return jsonify({'status': 400, 'reason': 'Missing required fields'}), 400

    if len(name) > 100:
        return jsonify({'status': 400, 'reason': 'Name too long (max 100)'}), 400

    if birth_year < 1000 or birth_year > 2024:
        return jsonify({'status': 400, 'reason': 'Birth year must be between 1000 and 2024'}), 400

    if len(country) > 50:
        return jsonify({'status': 400, 'reason': 'Country name too long (max 50)'}), 400

    new_author = Author(
        name=name,
        birth_year=birth_year,
        country=country
    )
    db.session.add(new_author)
    db.session.commit()
    return jsonify({'author': new_author.to_dict()}), 200


@app.route('/api/authors/<int:author_id>', methods = ['PATCH'])
def update_author(author_id):
    author = Author.query.get(author_id)
    if author is None:
        return jsonify({'status': 404, 'reason': 'Author not found'}), 404

    data = request.get_json()
    if data is None:
        return jsonify({'status': 400, 'reason': 'No data provided'}), 400

    if 'name' in data:
        new_name = data['name']
        if not new_name:
            return jsonify({'status': 400, 'reason': 'Name cannot be empty'}), 400
        if len(new_name) > 100:
            return jsonify({'status': 400, 'reason': 'Name too long'}), 400
        author.name = new_name
    if 'birth_year' in data:
        new_year = data['birth_year']
        if new_year < 1000 or new_year > 2024:
            return jsonify({'status': 400, 'reason': 'Birth year out of range'}), 400
        author.birth_year = new_year

    if 'country' in data:
        new_country = data['country']
        if not new_country:
            return jsonify({'status': 400, 'reason': 'Country cannot be empty'}), 400
        if len(new_country) > 50:
            return jsonify({'status': 400, 'reason': 'Country too long'}), 400
        author.country = new_country

    db.session.commit()
    return jsonify({'author': author.to_dict()}), 200


@app.route('/api/authors/<int:author_id>', methods = ['DELETE'])
def delete_author(author_id):
    author = Author.query.get(author_id)
    if author is None:
        return jsonify({'status': 404, 'reason': 'Author not found'}), 404

    db.session.delete(author)
    db.session.commit()


    return jsonify({'message': 'Author deleted'}), 202



@app.route('/api/books', methods = ['GET'])
def get_books():
    books_list = Book.query.all()
    result = []
    for b in books_list:
        result.append(b.to_dict())
    return jsonify({'list': result}), 200

@app.route('/api/books/<int:book_id>', methods = ['GET'])
def get_book(book_id):
    book = Book.query.get(book_id)
    if book is None:
        return jsonify({'status': 404, 'reason': 'Book not found'}), 404
    return jsonify({'book': book.to_dict()}), 200

@app.route('/api/books', methods = ['POST'])
def create_book():
    data = request.get_json()
    if data is None:
        return jsonify({'status': 400, 'reason': 'No data provided'}), 400

    title = data.get('title')
    year = data.get('year')
    genre = data.get('genre')
    pages = data.get('pages')
    author_id = data.get('author_id')

    if not title or not genre or year is None or pages is None or author_id is None:
        return jsonify({'status': 400, 'reason': 'Missing required fields'}), 400

    if len(title) > 100:
        return jsonify({'status': 400, 'reason': 'Title too long (max 100)'}), 400

    if year < 1000 or year > 2025:
        return jsonify({'status': 400, 'reason': 'Year must be between 1000 and 2025'}), 400

    if pages <= 0:
        return jsonify({'status': 400, 'reason': 'Pages must be > 0'}), 400


    author_check = Author.query.get(author_id)
    if author_check is None:
        return jsonify({'status': 404, 'reason': 'Author not found'}), 404

    new_book = Book(
        title=title,
        year=year,
        genre=genre,
        pages=pages,
        author_id=author_id
    )
    db.session.add(new_book)
    db.session.commit()

    return jsonify({'book': new_book.to_dict()}), 200


@app.route('/api/books/<int:book_id>', methods = ['PATCH'])
def update_book(book_id):
    book = Book.query.get(book_id)
    if book is None:
        return jsonify({'status': 404, 'reason': 'Book not found'}), 404


    data = request.get_json()
    if data is None:
        return jsonify({'status': 400, 'reason': 'No data provided'}), 400

    if 'title' in data:
        new_title = data['title']
        if not new_title:
            return jsonify({'status': 400, 'reason': 'Title cannot be empty'}), 400
        if len(new_title) > 100:
            return jsonify({'status': 400, 'reason': 'Title too long'}), 400
        book.title = new_title

    if 'year' in data:
        new_year = data['year']
        if new_year < 1000 or new_year > 2025:
            return jsonify({'status': 400, 'reason': 'Year out of range'}), 400
        book.year = new_year

    if 'genre' in data:
        new_genre = data['genre']
        if not new_genre:
            return jsonify({'status': 400, 'reason': 'Genre cannot be empty'}), 400
        book.genre = new_genre

    if 'pages' in data:
        new_pages = data['pages']
        if new_pages <= 0:
            return jsonify({'status': 400, 'reason': 'Pages must be > 0'}), 400
        book.pages = new_pages
    if 'author_id' in data:
        new_author_id = data['author_id']
        author_check = Author.query.get(new_author_id)
        if author_check is None:
            return jsonify({'status': 404, 'reason': 'Author not found'}), 404
        book.author_id = new_author_id

    db.session.commit()
    return jsonify({'book': book.to_dict()}), 200


@app.route('/api/books/<int:book_id>', methods = ['DELETE'])
def delete_book(book_id):
    book = Book.query.get(book_id)
    if book is None:
        return jsonify({'status': 404, 'reason': 'Book not found'}), 404

    db.session.delete(book)
    db.session.commit()
    return jsonify({'message': 'Book deleted'}), 202

if __name__ == '__main__':
    app.run(debug = True)