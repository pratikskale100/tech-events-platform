from flask import Flask


def create_app():
    app = Flask(__name__)
    app.config.from_object("config")

    from . import db
    db.init_app(app)

    from .routes import events
    app.register_blueprint(events.bp)

    return app