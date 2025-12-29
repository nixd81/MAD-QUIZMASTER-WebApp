from flask_security import UserMixin, RoleMixin
from flask_sqlalchemy import SQLAlchemy
import uuid
from werkzeug.security import check_password_hash


db = SQLAlchemy()


user_score_association = db.Table(
    'user_score_association',
    db.Column('user_id', db.Integer, db.ForeignKey('user.id'), primary_key=True),
    db.Column('score_id', db.Integer, db.ForeignKey('score.id'), primary_key=True)
)


class User(db.Model, UserMixin):
    __tablename__ = 'user'
   
    id = db.Column(db.Integer, primary_key=True)
    f_name = db.Column(db.String(30), nullable=True)  
    l_name = db.Column(db.String(30), nullable=True)  
    p_no = db.Column(db.String(15), nullable=True, unique=True)
    email = db.Column(db.String(30), nullable=False, unique=True)
    address = db.Column(db.String(50), nullable=True)  
    username = db.Column(db.String(20), nullable=False, unique=True)
    password = db.Column(db.String(255), nullable=False)
    dob = db.Column(db.Date, nullable=True)  
    qualifications = db.Column(db.String(100), nullable=True)  
    active = db.Column(db.Boolean, default=True)
    fs_uniquifier = db.Column(db.String(64), unique=True, nullable=False)


    roles = db.relationship('Role', secondary='user_roles', backref=db.backref('users', lazy=True))
    scores = db.relationship('Score', back_populates='user',cascade="all,delete-orphan")
    remarks = db.relationship('Remark', back_populates='user')


    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        if not self.fs_uniquifier:
            self.fs_uniquifier = str(uuid.uuid4())


    def verify_password(self, password):
        return check_password_hash(self.password, password)


class UserAnswer(db.Model):
    __tablename__ = 'user_answer'
   
    id = db.Column(db.Integer, primary_key=True)
    question_id = db.Column(db.Integer, db.ForeignKey('question.id'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    score_id = db.Column(db.Integer, db.ForeignKey('score.id'))  


    # Relationships
    score = db.relationship('Score', back_populates='user_answers')
    selected_option = db.Column(db.String(50), nullable=True)
    question = db.relationship('Question', backref='user_answers')


class Score(db.Model):
    __tablename__ = 'score'
   
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    quiz_id = db.Column(db.Integer, db.ForeignKey('quiz.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=db.func.current_timestamp())


    user = db.relationship('User', back_populates='scores')
    quiz = db.relationship('Quiz', back_populates='scores')
    user_answers = db.relationship('UserAnswer', back_populates='score',cascade="all,delete-orphan")


class Role(db.Model, RoleMixin):
    __tablename__ = 'roles'
   
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), unique=True, nullable=False)
    description = db.Column(db.String)


class UserRoles(db.Model):
    __tablename__ = 'user_roles'
   
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    role_id = db.Column(db.Integer, db.ForeignKey('roles.id'))


class Subject(db.Model):
    __tablename__ = 'subject'
   
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(30), unique=True, nullable=False)
    chapters = db.relationship('Chapter', back_populates='subject', cascade="all, delete-orphan")


class Chapter(db.Model):
    __tablename__ = 'chapter'
   
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(20), nullable=False)
    subject_id = db.Column(db.Integer, db.ForeignKey('subject.id',ondelete='CASCADE'), nullable=False)
    desc = db.Column(db.String(100))


    subject = db.relationship('Subject', back_populates='chapters')
    quizzes = db.relationship('Quiz', back_populates='chapter', cascade="all,delete-orphan")


class Quiz(db.Model):
    __tablename__ = 'quiz'
   
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(20), nullable=False)
    chapter_id = db.Column(db.Integer, db.ForeignKey('chapter.id', ondelete='CASCADE'), nullable=False)
    duration = db.Column(db.Integer, nullable=False)


    chapter = db.relationship('Chapter', back_populates='quizzes')
    questions = db.relationship('Question', back_populates='quiz', cascade="all,delete-orphan")
    scores = db.relationship('Score', back_populates='quiz', cascade="all,delete-orphan")
    remarks = db.relationship('Remark', back_populates='quiz')


class Question(db.Model):
    __tablename__ = 'question'
   
    id = db.Column(db.Integer, primary_key=True)
    statement = db.Column(db.String(50), nullable=False)
    op1 = db.Column(db.String(50), nullable=False)
    op2 = db.Column(db.String(50), nullable=False)
    op3 = db.Column(db.String(50), nullable=False)
    op4 = db.Column(db.String(50), nullable=False)
    correct = db.Column(db.String(50), nullable=False)
    difficulty = db.Column(db.String(20), nullable=False)
    quiz_id = db.Column(db.Integer, db.ForeignKey('quiz.id', ondelete='CASCADE'), nullable=False)


    quiz = db.relationship('Quiz', back_populates='questions')


class Remark(db.Model):
    __tablename__ = 'remark'
   
    id = db.Column(db.Integer, primary_key=True)
    quiz_id = db.Column(db.Integer, db.ForeignKey('quiz.id'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    comment = db.Column(db.String(255), nullable=False)


    quiz = db.relationship('Quiz', back_populates='remarks')
    user = db.relationship('User', back_populates='remarks')


class Bookmark(db.Model):
    __tablename__ = 'bookmark'
   
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    question_id = db.Column(db.Integer, db.ForeignKey('question.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=db.func.current_timestamp())


    user = db.relationship('User', backref='bookmarks')
    question = db.relationship('Question', backref='bookmarks')


def is_admin(user):
    return any(role.name == 'admin' for role in user.roles)


def is_user(user):
    return any(role.name == 'user' for role in user.roles)



class Notification(db.Model):
    __tablename__ = 'notification'
   
    id = db.Column(db.Integer, primary_key=True)
    sender_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    recipient_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    subject = db.Column(db.String(100), nullable=False)
    message = db.Column(db.Text, nullable=False)
    sent_at = db.Column(db.DateTime, default=db.func.current_timestamp())
    recipient_type = db.Column(db.String(20), nullable=False, default="all")
    status = db.Column(db.String(20), nullable=False, default="sent")


    sender = db.relationship('User', foreign_keys=[sender_id], backref='sent_notifications')
    recipient = db.relationship('User', foreign_keys=[recipient_id], backref='received_notifications') 