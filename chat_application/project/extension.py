from flask_jwt_extended import JWTManager
from flask_sqlalchemy import SQLAlchemy
from flask_socketio import SocketIO

jwt = JWTManager()
db = SQLAlchemy()

socketio = SocketIO(cors_allowed_origins="*") # for development