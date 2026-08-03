from pathlib import Path

from flask import Flask

from .models import init_db
from .routes import main_bp


def create_app():
    app = Flask(
        __name__,
        template_folder=str(Path(__file__).resolve().parent.parent / "templates"),
        static_folder=str(Path(__file__).resolve().parent.parent / "frontend"),
    )
    app.register_blueprint(main_bp)
    init_db()
    return app
