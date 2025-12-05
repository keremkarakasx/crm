import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

class Config:
    SECRET_KEY = "secret-key-change-me"

    # Local SQLite DB
    SQLALCHEMY_DATABASE_URI = "sqlite:///" + os.path.join(BASE_DIR, "crm.db")

    SQLALCHEMY_TRACK_MODIFICATIONS = False
