import os
from flask import Flask

from .db import init_db, close_db


def create_app():
    app = Flask(__name__)
    app.config["SECRET_KEY"] = "dev-secret-key"

    # SQLite файл будет лежать в папке instance/
    app.config["DATABASE"] = os.path.join(app.instance_path, "bizflow.db")

    # Закрытие БД после запроса
    app.teardown_appcontext(close_db)

    # Создание таблиц при первом запуске
    with app.app_context():
        init_db()

    from .routes import main_bp
    app.register_blueprint(main_bp)

    from .auth import auth_bp
    app.register_blueprint(auth_bp)

    return app