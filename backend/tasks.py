from backend.celery_worker import celery
from backend import create_app, db
from backend.models import User, Score, Quiz, Chapter, Subject, UserAnswer, Question
from datetime import datetime
import smtplib
from email.mime.text import MIMEText

def send_email(to_email, subject, html_body):
    SMTP_SERVER = 'smtp.gmail.com'
    SMTP_PORT = 587
    SMTP_USER = 'desainirmit4@gmail.com'
    SMTP_PASS = 'tkkw xsqz pdyv yxle'
    msg = MIMEText(html_body, 'html')
    msg['Subject'] = subject
    msg['From'] = SMTP_USER
    msg['To'] = to_email
    with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
        server.starttls()
        server.login(SMTP_USER, SMTP_PASS)
        server.sendmail(SMTP_USER, [to_email], msg.as_string())

def generate_html_report(user, month, subject_data):
    # subject_data: {subject_name: {chapter_name: [quiz_attempts]}}
    html = f"""
    <html>
    <head>
        <style>
            table {{ border-collapse: collapse; width: 100%; }}
            th, td {{ border: 1px solid #ddd; padding: 8px; }}
            th {{ background-color: #f2f2f2; }}
        </style>
    </head>
    <body>
        <h2>Monthly Activity Report - {month}</h2>
        <p>Hello {user.f_name or user.username},</p>
        <p>Here is your activity summary for {month}:</p>
    """
    for subject, chapters in subject_data.items():
        html += f"<h3>Subject: {subject}</h3>"
        for chapter, quizzes in chapters.items():
            html += f"<h4>Chapter: {chapter}</h4>"
            html += """
            <table>
                <tr>
                    <th>Quiz</th>
                    <th>Date</th>
                    <th>Score (%)</th>
                    <th>Correct/Total</th>
                </tr>
            """
            for attempt in quizzes:
                html += f"""
                <tr>
                    <td>{attempt['quiz_name']}</td>
                    <td>{attempt['date_taken']}</td>
                    <td>{attempt['score_percentage']}</td>
                    <td>{attempt['correct_answers']}/{attempt['total_questions']}</td>
                </tr>
                """
            html += "</table>"
    html += "<p>Keep up the good work!</p></body></html>"
    return html

@celery.task
def send_monthly_activity_report():
    app = create_app()
    with app.app_context():
        now = datetime.utcnow()
        month = now.strftime('%B %Y')
        first_day = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
        users = User.query.filter_by(active=True).all()
        for user in users:
            subject_data = {}
            attempts = Score.query.filter(
                Score.user_id == user.id,
                Score.created_at >= first_day
            ).all()
            for score in attempts:
                quiz = Quiz.query.get(score.quiz_id)
                chapter = Chapter.query.get(quiz.chapter_id)
                subject = Subject.query.get(chapter.subject_id)
                user_answers = UserAnswer.query.filter_by(score_id=score.id).all()
                correct_answers = 0
                total_questions = len(user_answers)
                for ua in user_answers:
                    question = Question.query.get(ua.question_id)
                    if question and ua.selected_option == question.correct:
                        correct_answers += 1
                score_percentage = round((correct_answers / total_questions) * 100, 2) if total_questions > 0 else 0
                # Organize data
                subj_dict = subject_data.setdefault(subject.name, {})
                chap_list = subj_dict.setdefault(chapter.name, [])
                chap_list.append({
                    'quiz_name': quiz.name,
                    'date_taken': score.created_at.strftime('%Y-%m-%d'),
                    'score_percentage': score_percentage,
                    'correct_answers': correct_answers,
                    'total_questions': total_questions
                })
            if user.email:
                html = generate_html_report(user, month, subject_data)
                send_email(user.email, f"Your Monthly Activity Report - {month}", html)
from celery import shared_task
import csv
from io import StringIO
from backend.models import User, Score, UserAnswer, Question
from backend import create_app, db

@shared_task
def generate_user_report_csv():
    app = create_app()
    with app.app_context():
        users = User.query.all()
        output = StringIO()
        writer = csv.writer(output)
        writer.writerow(['User ID', 'Name', 'Email', 'Phone', 'Quizzes Taken', 'Average Score (%)'])
        for user in users:
            scores = Score.query.filter_by(user_id=user.id).all()
            quiz_count = len(scores)
            total_percentage = 0
            for score in scores:
                user_answers = UserAnswer.query.filter_by(score_id=score.id).all()
                total_questions = len(user_answers)
                if total_questions == 0:
                    continue
                correct_answers = 0
                for ua in user_answers:
                    question = Question.query.get(ua.question_id)
                    if question and ua.selected_option == question.correct:
                        correct_answers += 1
                percentage = (correct_answers / total_questions) * 100
                total_percentage += percentage
            avg_score = round(total_percentage / quiz_count, 2) if quiz_count > 0 else 0
            writer.writerow([
                user.id,
                f"{user.f_name or ''} {user.l_name or ''}".strip(),
                user.email,
                user.p_no or "N/A",
                quiz_count,
                avg_score
            ])
        output.seek(0)
        with open('/tmp/user_report.csv', 'w') as f:
            f.write(output.getvalue())
       

