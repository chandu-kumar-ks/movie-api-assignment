from flask import Blueprint, jsonify, request
from extensions import db
from models.movie import Movie



movie_bp = Blueprint('movie_bp', __name__)

# GET ALL MOVIES
@movie_bp.route('/allmovie', methods=['GET'])
def get_all_movies():

    limit = request.args.get('limit', 100, type=int)
    sort = request.args.get('sort', 'title')
    order = request.args.get('order', 'asc')

    if limit > 100:
        limit = 100

    query = Movie.query

    if sort == 'title':

        if order == 'desc':
            query = query.order_by(Movie.title.desc())
        else:
            query = query.order_by(Movie.title.asc())

    movies = query.limit(limit).all()

    return jsonify([movie.to_dict() for movie in movies])


# GET MOVIE DETAIL
@movie_bp.route('/movie-detail/<int:id>', methods=['GET'])
def get_movie(id):

    movie = Movie.query.get(id)

    if not movie:
        return jsonify({"error": "Movie not found"}), 404

    return jsonify(movie.to_dict())


# ADD MOVIE
@movie_bp.route('/add-movie', methods=['POST'])
def add_movie():

    data = request.get_json()

    if not data.get('title') or not data.get('description'):
        return jsonify({"error": "Missing fields"}), 400

    movie = Movie(
        title=data['title'],
        description=data['description']
    )

    db.session.add(movie)
    db.session.commit()

    return jsonify(movie.to_dict()), 201


# UPDATE MOVIE
@movie_bp.route('/update-movie/<int:id>', methods=['PUT'])
def update_movie(id):

    movie = Movie.query.get(id)

    if not movie:
        return jsonify({"error": "Movie not found"}), 404

    data = request.get_json()

    movie.title = data.get('title', movie.title)
    movie.description = data.get('description', movie.description)

    db.session.commit()

    return jsonify(movie.to_dict())


# DELETE MOVIE
@movie_bp.route('/delete-movie/<int:id>', methods=['DELETE'])
def delete_movie(id):

    movie = Movie.query.get(id)

    if not movie:
        return jsonify({"error": "Movie not found"}), 404

    db.session.delete(movie)
    db.session.commit()

    return jsonify({"message": "Movie deleted successfully"})