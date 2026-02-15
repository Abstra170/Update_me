from flask import Flask
from .extension import jwt,db
from .config import Config
from . import socket_events
from .extension import socketio

# from models.user_model import User

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)


    jwt.init_app(app)
    db.init_app(app)
    socketio.init_app(app)

    # create data base
    from .models.user_model import User
    with app.app_context():
        db.create_all()

    from .controllers.auth_controller import auth_bp
    from .controllers.home_controller import home_bp
    from .controllers.chat_controller import chat_bp


    app.register_blueprint(auth_bp)
    app.register_blueprint(home_bp)
    app.register_blueprint(chat_bp)

    return app
