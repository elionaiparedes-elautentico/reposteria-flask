from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_admin import Admin
from flask_migrate import Migrate

db = SQLAlchemy()
migrate = Migrate()
login_manager = LoginManager()
admin = Admin(name="Panel Administrador")
# El login vive dentro del blueprint "auth" (auth.login)
login_manager.login_view = "auth.login"