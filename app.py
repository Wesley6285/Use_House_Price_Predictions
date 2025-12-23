from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from config import settings

db=SQLAlchemy()
def create_app():
    app=Flask(__name__)
    secretkey=settings.env_file
    app.secret_key=secretkey
    app.config["SQLALCHEMY_DATABASE_URI"]=settings.mysql_url
    app.config["SQLALCHEMY_MODIFICATIONS"]=False
    db.init_app(app)
    from dbmodel.databasemodel import dbmodel
    from routers.endpoints import main
    app.register_blueprint(main)
    return app
