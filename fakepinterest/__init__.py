from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_bcrypt import Bcrypt
import os

app = Flask(__name__)

uri = os.getenv("DATABASE_URL", "sqlite:///comunidade.db")
if uri.startswith("postgres://"):
    uri = uri.replace("postgres://", "postgresql+psycopg2://", 1)
elif uri.startswith("postgresql://"):
    uri = uri.replace("postgresql://", "postgresql+psycopg2://", 1)

app.config["SQLALCHEMY_DATABASE_URI"] = uri
app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "chave-so-para-teste-local")
app.config["UPLOAD_FOLDER"] = os.path.join(app.root_path, "static/fotos_posts")

database = SQLAlchemy(app)
bcrypt = Bcrypt(app)
login_manager = LoginManager(app)
login_manager.login_view = "homepage"

from fakepinterest import routes, models

with app.app_context():
    database.create_all()