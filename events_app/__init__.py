from flask import Flask


def create_app():
    app = Flask(__name__)
    app.config.from_object("config")

    from . import db
    db.init_app(app)

    from .routes import events, auth, bookings, admin
    app.register_blueprint(events.bp)
    app.register_blueprint(auth.bp)
    app.register_blueprint(bookings.bp)
    app.register_blueprint(admin.bp)

    return app