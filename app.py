# Root Flask entrypoint used by Dockerfile via FLASK_APP=app.py
# This file imports the application factory from the app package.
from app import create_app

app = create_app()
