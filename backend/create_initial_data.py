import sys
import os
from werkzeug.security import generate_password_hash, check_password_hash

current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.abspath(os.path.join(current_dir, '..'))
sys.path.insert(0, parent_dir)

from app import app, db
from flask_security import SQLAlchemyUserDatastore, hash_password
from models import User, Role

with app.app_context():
    db.create_all()
    userdatastore = SQLAlchemyUserDatastore(db, User, Role)

    # Create roles if they don't exist
    userdatastore.find_or_create_role(name='admin', description='Superuser')
    userdatastore.find_or_create_role(name='student', description='General student user')

    # Create admin user if not exists
    if not userdatastore.find_user(email='desainirmit4@gmail.com'):

        userdatastore.create_user(
            f_name='Nirmit',
            l_name='Desai',
            email='desainirmit4@gmail.com',
            username='nirmit',
            password=generate_password_hash('pass'),
            fs_uniquifier='admin-unique-id',
            roles=['admin'],
            active=True
        )

    db.session.commit()
    print("Initial roles and admin user created.")
