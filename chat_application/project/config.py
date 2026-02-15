from datetime import timedelta
class Config:
    SECRET_KEY = "1234abc"
    JWT_SECRET_KEY = "4567defg"

    SQLALCHEMY_DATABASE_URI = "sqlite:///app.db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # store JWT in cookies (secure)
    JWT_TOKEN_LOCATION = ["cookies"]
    JWT_ACCESS_COOKIE_PATH = "/"
    JWT_REFRESH_COOKIE_PATH = "/auth/refresh"

    # token expiry
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(minutes=15)
    JWT_REFRESH_TOKEN_EXPIRES = timedelta(days=7)

    # DEV MODE: easier for HTML forms
    # Later in production you should enable CSRF protection.
    JWT_COOKIE_CSRF_PROTECT = False