from flask import Flask
from extensions import db

# Create Flask application
def create_app():

    app = Flask(__name__)

    # Database configuration
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///movies.db'

    # Disable modification tracking
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    # Connect database
    db.init_app(app)

    # Import routes
    from routes.movie_routes import movie_bp

    # Register routes
    app.register_blueprint(movie_bp)

    return app

# Create app object
app = create_app()

# Run application
if __name__ == '__main__':
    app.run(debug=True)