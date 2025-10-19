from flask import Flask
from .models import db
from .routes import bp

def create_app(test_config: dict | None = None):
    app = Flask(__name__)
    app.config.from_object("config.Config")
    if test_config:
        app.config.update(test_config)
    db.init_app(app)

    with app.app_context():
        from .models import Expense  # noqa
        db.create_all()

    app.register_blueprint(bp)
    return app
