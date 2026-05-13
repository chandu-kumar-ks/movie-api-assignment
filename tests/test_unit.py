from models.movie import Movie

def test_movie_object():

    movie = Movie(
        title="Avatar",
        description="Sci-fi movie"
    )

    assert movie.title == "Avatar"
    assert movie.description == "Sci-fi movie"