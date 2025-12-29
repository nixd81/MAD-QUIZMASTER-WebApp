from flask import Flask
from backend.config import LocalDevelopmentConfig
from backend.models import db

def create_app():
    app = Flask(__name__)  
    app.config.from_object(LocalDevelopmentConfig)  

    db.init_app(app)  

    return app 

