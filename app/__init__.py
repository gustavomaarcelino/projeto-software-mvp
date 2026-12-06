
from pathlib import Path

from flask import Flask

from app.database import close_db, init_db
from app.routes import main


def create_app() -> Flask:

    app = Flask(__name__)

    app.config["DATABASE"] = str(
        Path(app.instance_path) / "doacoes.db"
    )

    Path(app.instance_path).mkdir(
        parents=True,
        exist_ok=True
    )

    app.register_blueprint(main)

    with app.app_context():
        init_db()

    app.teardown_appcontext(close_db)

    return app
