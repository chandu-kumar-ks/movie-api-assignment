from app import create_app
from extensions import db

app = create_app()

client = app.test_client()

def test_get_all_movies():

    response = client.get('/allmovie')

    assert response.status_code == 200


def test_add_movie():

    response = client.post('/add-movie', json={
        "title": "Titanic",
        "description": "Romantic movie"
    })

    assert response.status_code == 201


def test_movie_detail():

    response = client.get('/movie-detail/1')

    assert response.status_code in [200, 404]


def test_update_movie():

    response = client.put('/update-movie/1', json={
        "title": "Updated Movie",
        "description": "Updated Description"
    })

    assert response.status_code in [200, 404]


def test_delete_movie():

    response = client.delete('/delete-movie/1')

    assert response.status_code in [200, 404]