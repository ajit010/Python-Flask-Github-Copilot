from flask import Flask


def create_app() -> Flask:
    """Create and configure the Flask application.

    Using an application factory keeps the app initialization clean and allows
    the application to be imported safely during Docker build and runtime.
    """
    app = Flask(__name__)

    # Register routes from a separate module for better organization.
    from .views import register_routes
    register_routes(app)

    return app
