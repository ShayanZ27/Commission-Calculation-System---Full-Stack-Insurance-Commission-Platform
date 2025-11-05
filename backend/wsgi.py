# backend/wsgi.py
from app import create_app  # if you have factory; else from app import app
app = create_app()          # if you already expose `app` directly, just: from app import app
