import pytest
from app import app, db
from models import Author, Book


def test_get_authors_empty():

    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test_library.db'

    with app.test_client() as client:
        with app.app_context():
            db.create_all()

        response = client.get('/api/authors')
        assert response.status_code == 200
        data = response.get_json()
        assert data['list'] == []

        with app.app_context():
            db.session.remove()
            db.drop_all()


def test_create_author():
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test_library.db'

    with app.test_client() as client:
        with app.app_context():
            db.create_all()

        response = client.post('/api/authors', json={
            'name': 'Лев Толстой',
            'birth_year': 1828,
            'country': 'Россия'
        })
        assert response.status_code == 200
        data = response.get_json()
        assert data['author']['name'] == 'Лев Толстой'
        assert data['author']['birth_year'] == 1828
        assert data['author']['country'] == 'Россия'

        with app.app_context():
            db.session.remove()
            db.drop_all()


def test_create_author_missing_name():
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test_library.db'

    with app.test_client() as client:
        with app.app_context():
            db.create_all()

        response = client.post('/api/authors', json={
            'birth_year': 1828,
            'country': 'Россия'
        })
        assert response.status_code == 400
        data = response.get_json()
        assert data['status'] == 400

        with app.app_context():
            db.session.remove()
            db.drop_all()


def test_create_author_missing_birth_year():
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test_library.db'

    with app.test_client() as client:
        with app.app_context():
            db.create_all()

        response = client.post('/api/authors', json={
            'name': 'Лев Толстой',
            'country': 'Россия'
        })
        assert response.status_code == 400

        with app.app_context():
            db.session.remove()
            db.drop_all()


def test_create_author_wrong_birth_year():
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test_library.db'

    with app.test_client() as client:
        with app.app_context():
            db.create_all()

        response = client.post('/api/authors', json={
            'name': 'Лев Толстой',
            'birth_year': 3000,
            'country': 'Россия'
        })
        assert response.status_code == 400

        with app.app_context():
            db.session.remove()
            db.drop_all()


def test_get_author_by_id():
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test_library.db'

    with app.test_client() as client:
        with app.app_context():
            db.create_all()

        client.post('/api/authors', json={
            'name': 'Лев Толстой',
            'birth_year': 1828,
            'country': 'Россия'
        })
        response = client.get('/api/authors/1')
        assert response.status_code == 200
        data = response.get_json()
        assert data['author']['name'] == 'Лев Толстой'

        with app.app_context():
            db.session.remove()
            db.drop_all()


def test_get_author_not_found():
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test_library.db'

    with app.test_client() as client:
        with app.app_context():
            db.create_all()

        response = client.get('/api/authors/999')
        assert response.status_code == 404

        with app.app_context():
            db.session.remove()
            db.drop_all()


def test_get_all_authors():
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test_library.db'

    with app.test_client() as client:
        with app.app_context():
            db.create_all()

        client.post('/api/authors', json={'name': 'Толстой', 'birth_year': 1828, 'country': 'Россия'})
        client.post('/api/authors', json={'name': 'Пушкин', 'birth_year': 1799, 'country': 'Россия'})

        response = client.get('/api/authors')
        assert response.status_code == 200
        data = response.get_json()
        assert len(data['list']) == 2

        with app.app_context():
            db.session.remove()
            db.drop_all()


def test_update_author():
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test_library.db'

    with app.test_client() as client:
        with app.app_context():
            db.create_all()

        client.post('/api/authors', json={
            'name': 'Лев Толстой',
            'birth_year': 1828,
            'country': 'Россия'
        })
        response = client.patch('/api/authors/1', json={'country': 'USSR'})
        assert response.status_code == 200
        data = response.get_json()
        assert data['author']['country'] == 'USSR'

        with app.app_context():
            db.session.remove()
            db.drop_all()


def test_update_author_not_found():
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test_library.db'

    with app.test_client() as client:
        with app.app_context():
            db.create_all()

        response = client.patch('/api/authors/999', json={'country': 'СССР'})
        assert response.status_code == 404

        with app.app_context():
            db.session.remove()
            db.drop_all()


def test_update_author_wrong_year():
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test_library.db'

    with app.test_client() as client:
        with app.app_context():
            db.create_all()

        client.post('/api/authors', json={
            'name': 'Лев Толстой',
            'birth_year': 1828,
            'country': 'Россия'
        })
        response = client.patch('/api/authors/1', json={'birth_year': 9999})
        assert response.status_code == 400

        with app.app_context():
            db.session.remove()
            db.drop_all()


def test_delete_author():
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test_library.db'

    with app.test_client() as client:
        with app.app_context():
            db.create_all()

        client.post('/api/authors', json={
            'name': 'Лев Толстой',
            'birth_year': 1828,
            'country': 'Россия'
        })
        response = client.delete('/api/authors/1')
        assert response.status_code == 202

        with app.app_context():
            db.session.remove()
            db.drop_all()


def test_delete_author_not_found():
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test_library.db'

    with app.test_client() as client:
        with app.app_context():
            db.create_all()

        response = client.delete('/api/authors/999')
        assert response.status_code == 404

        with app.app_context():
            db.session.remove()
            db.drop_all()



def test_get_books_empty():
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test_library.db'

    with app.test_client() as client:
        with app.app_context():
            db.create_all()

        response = client.get('/api/books')
        assert response.status_code == 200
        data = response.get_json()
        assert data['list'] == []

        with app.app_context():
            db.session.remove()
            db.drop_all()


def test_create_book():
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test_library.db'

    with app.test_client() as client:
        with app.app_context():
            db.create_all()

        client.post('/api/authors', json={
            'name': 'Лев Толстой',
            'birth_year': 1828,
            'country': 'Россия'
        })
        response = client.post('/api/books', json={
            'title': 'Война и мир',
            'year': 1869,
            'genre': 'Роман',
            'pages': 1225,
            'author_id': 1
        })
        assert response.status_code == 200
        data = response.get_json()
        assert data['book']['title'] == 'Война и мир'
        assert data['book']['author_id'] == 1

        with app.app_context():
            db.session.remove()
            db.drop_all()


def test_create_book_missing_title():
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test_library.db'

    with app.test_client() as client:
        with app.app_context():
            db.create_all()

        client.post('/api/authors', json={
            'name': 'Лев Толстой',
            'birth_year': 1828,
            'country': 'Россия'
        })
        response = client.post('/api/books', json={
            'year': 1869,
            'genre': 'Роман',
            'pages': 1225,
            'author_id': 1
        })
        assert response.status_code == 400

        with app.app_context():
            db.session.remove()
            db.drop_all()


def test_create_book_wrong_year():
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test_library.db'

    with app.test_client() as client:
        with app.app_context():
            db.create_all()

        client.post('/api/authors', json={
            'name': 'Лев Толстой',
            'birth_year': 1828,
            'country': 'Россия'
        })
        response = client.post('/api/books', json={
            'title': 'Война и мир',
            'year': 3000,
            'genre': 'Роман',
            'pages': 1225,
            'author_id': 1
        })
        assert response.status_code == 400

        with app.app_context():
            db.session.remove()
            db.drop_all()


def test_create_book_wrong_pages():
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test_library.db'

    with app.test_client() as client:
        with app.app_context():
            db.create_all()

        client.post('/api/authors', json={
            'name': 'Лев Толстой',
            'birth_year': 1828,
            'country': 'Россия'
        })
        response = client.post('/api/books', json={
            'title': 'Война и мир',
            'year': 1869,
            'genre': 'Роман',
            'pages': -5,
            'author_id': 1
        })
        assert response.status_code == 400

        with app.app_context():
            db.session.remove()
            db.drop_all()


def test_create_book_author_not_found():
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test_library.db'

    with app.test_client() as client:
        with app.app_context():
            db.create_all()

        response = client.post('/api/books', json={
            'title': 'Война и мир',
            'year': 1869,
            'genre': 'Роман',
            'pages': 1225,
            'author_id': 999
        })
        assert response.status_code == 404

        with app.app_context():
            db.session.remove()
            db.drop_all()


def test_get_book_by_id():
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test_library.db'

    with app.test_client() as client:
        with app.app_context():
            db.create_all()

        client.post('/api/authors', json={
            'name': 'Лев Толстой',
            'birth_year': 1828,
            'country': 'Россия'
        })
        client.post('/api/books', json={
            'title': 'Война и мир',
            'year': 1869,
            'genre': 'Роман',
            'pages': 1225,
            'author_id': 1
        })
        response = client.get('/api/books/1')
        assert response.status_code == 200
        data = response.get_json()
        assert data['book']['title'] == 'Война и мир'

        with app.app_context():
            db.session.remove()
            db.drop_all()


def test_get_book_not_found():
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test_library.db'

    with app.test_client() as client:
        with app.app_context():
            db.create_all()

        response = client.get('/api/books/999')
        assert response.status_code == 404

        with app.app_context():
            db.session.remove()
            db.drop_all()


def test_get_all_books():
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test_library.db'

    with app.test_client() as client:
        with app.app_context():
            db.create_all()

        client.post('/api/authors', json={
            'name': 'Лев Толстой',
            'birth_year': 1828,
            'country': 'Россия'
        })
        client.post('/api/books', json={
            'title': 'Война и мир',
            'year': 1869,
            'genre': 'Роман',
            'pages': 1225,
            'author_id': 1
        })
        client.post('/api/books', json={
            'title': 'Анна Каренина',
            'year': 1878,
            'genre': 'Роман',
            'pages': 864,
            'author_id': 1
        })
        response = client.get('/api/books')
        assert response.status_code == 200
        data = response.get_json()
        assert len(data['list']) == 2

        with app.app_context():
            db.session.remove()
            db.drop_all()


def test_update_book():
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test_library.db'

    with app.test_client() as client:
        with app.app_context():
            db.create_all()

        client.post('/api/authors', json={
            'name': 'Лев Толстой',
            'birth_year': 1828,
            'country': 'Россия'
        })
        client.post('/api/books', json={
            'title': 'Война и мир',
            'year': 1869,
            'genre': 'Роман',
            'pages': 1225,
            'author_id': 1
        })
        response = client.patch('/api/books/1', json={'genre': 'Исторический роман'})
        assert response.status_code == 200
        data = response.get_json()
        assert data['book']['genre'] == 'Исторический роман'

        with app.app_context():
            db.session.remove()
            db.drop_all()


def test_update_book_not_found():
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test_library.db'

    with app.test_client() as client:
        with app.app_context():
            db.create_all()

        response = client.patch('/api/books/999', json={'genre': 'Роман'})
        assert response.status_code == 404

        with app.app_context():
            db.session.remove()
            db.drop_all()


def test_delete_book():
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test_library.db'

    with app.test_client() as client:
        with app.app_context():
            db.create_all()

        client.post('/api/authors', json={
            'name': 'Лев Толстой',
            'birth_year': 1828,
            'country': 'Россия'
        })
        client.post('/api/books', json={
            'title': 'Война и мир',
            'year': 1869,
            'genre': 'Роман',
            'pages': 1225,
            'author_id': 1
        })
        response = client.delete('/api/books/1')
        assert response.status_code == 202

        with app.app_context():
            db.session.remove()
            db.drop_all()


def test_delete_book_not_found():
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test_library.db'

    with app.test_client() as client:
        with app.app_context():
            db.create_all()

        response = client.delete('/api/books/999')
        assert response.status_code == 404

        with app.app_context():
            db.session.remove()
            db.drop_all()