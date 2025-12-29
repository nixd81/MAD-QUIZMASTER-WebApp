import uuid
from flask_login import current_user, login_required
from backend.config import LocalDevelopmentConfig
from backend.models import Notification, db, User, Role, UserRoles,Subject,Chapter,Quiz,Question,UserAnswer,Score,Bookmark
from flask import Flask, request, jsonify
from flask_security import Security, SQLAlchemyUserDatastore
from werkzeug.security import generate_password_hash, check_password_hash
from flask_cors import CORS
from datetime import datetime, timedelta
from flask_security import roles_required
from flask_login import login_user
from sqlite3 import IntegrityError
from datetime import datetime, timedelta
from collections import defaultdict
from flask import send_file
from io import StringIO, BytesIO
import csv


app = Flask(__name__)
app.config.from_object(LocalDevelopmentConfig)
app.config["SECURITY_PASSWORD_HASH"] = "bcrypt"
CORS(
    app,
    supports_credentials=True,
    origins=["http://127.0.0.1:5173", "http://localhost:5173"],
    methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["Content-Type", "Authorization"]
)


db.init_app(app)



user_datastore = SQLAlchemyUserDatastore(db, User, Role)
security = Security(app, user_datastore)
@app.route('/registerr', methods=['POST'])
def register():
    print("Debugging: Checking username")
 
    data = request.get_json()#stores the data sent by frontend into a dictionary 
    print("Received Data:", data) 


    required_fields = ['f_name', 'l_name', 'p_no', 'email', 'username', 'password', 'dob', 'address', 'qualifications','role']
    missing_fields = [field for field in required_fields if field not in data or not data[field]]

    if missing_fields:
        print("Missing fields:", missing_fields)
        return jsonify({"error": f"Missing or empty fields: {', '.join(missing_fields)}"}), 400
    try:
        dob = datetime.strptime(data['dob'], "%Y-%m-%d").date()  
    except ValueError:
        return jsonify({"error": "Invalid date format. Use YYYY-MM-DD."}), 400

    if User.query.filter_by(username=data['username']).first():
        return jsonify({"error": "Username already exists"}), 400

    if User.query.filter_by(email=data['email']).first():
        return jsonify({"error": "Email already exists"}), 400

    hashed_password = generate_password_hash(data['password'])

    new_user = User(#new user object created
        f_name=data['f_name'],
        l_name=data['l_name'],
        p_no=data['p_no'],
        email=data['email'],
        username=data['username'],
        password=hashed_password,
        dob=dob,
        address=data['address'],
        qualifications=data['qualifications'],
        active=True,
        fs_uniquifier=str(uuid.uuid4())  #Flask security identifier
    )

    try:
        
        role = Role.query.filter_by(name="student").first()
        if not role:
            return jsonify({"error": "Invalid role specified"}), 400

       
        db.session.add(new_user)
        db.session.flush()# writes data to the database temporarily without committing.
        #flush is used so we can get the newly generated user if from database use it to assign user role then commit to database finally
    
        user_role = UserRoles(user_id=new_user.id, role_id=role.id)
        db.session.add(user_role)

        db.session.commit()  
        print("User registered successfully!")
        return jsonify({"message": "Registration successful"}), 201

    except Exception as e:
        db.session.rollback()  #undoes database changes
        print("Error:", str(e))
        return jsonify({"error": "Database error"}), 500
@app.route('/loginn', methods=['POST'])
def login():
    if request.method == 'OPTIONS':
        return '', 200
    with app.app_context():
        print("Login API called")

        data = request.get_json()
        print("Received login data:", data)

        if not data or "email" not in data or "password" not in data:
            print("Missing email or password")
            return jsonify({"message": "Missing email or password"}), 400

        user = User.query.filter_by(email=data["email"]).first()

        if not user:
            print(f"User not found for email: {data['email']}")
            return jsonify({"message": "Invalid credentials"}), 401

        print("Stored hashed password:", user.password)
        print("User entered password:", data["password"])
        print(f"Retrieved password hash: {user.password}")

        if not check_password_hash(user.password, data["password"]):
            print(" Password check failed")
            return jsonify({"message": "Invalid credentials"}), 401
        login_user(user)
        user_role = UserRoles.query.filter_by(user_id=user.id).first()
        role_name = Role.query.get(user_role.role_id).name if user_role else "unknown"

        print(f" Login successful for {user.email} | Role: {role_name}")

        return jsonify({
            "message": "Login successful",
            "role": role_name,
            "user_id": user.id
        }), 200 
@app.route('/student-dashboard', methods=['GET'])
def dashboard():
    print("Student Dashboard Accessed")
    return jsonify({"message": "Welcome to the student dashboard!"})
@app.route('/admin-dashboard', methods=['GET'])
def Admindashboard():
    print("Admin Dashboard Accessed")
    return jsonify({"message": "Welcome to the admin dashboard!"})


@app.route('/add-new-quiz', methods=['POST'])
def add_quiz():
    data = request.json
    
    subject = Subject.query.filter_by(name=data['subject']).first()
    if not subject:
        subject = Subject(name=data['subject'])
        db.session.add(subject)
        db.session.commit()
    
    chapter = Chapter.query.filter_by(name=data['chapter'], subject_id=subject.id).first()
    if not chapter:
        chapter = Chapter(name=data['chapter'], desc=data['description'], subject_id=subject.id)
        db.session.add(chapter)
        db.session.commit()
    
    new_quiz = Quiz(name=data['name'], chapter_id=chapter.id, duration=data['duration'])
    db.session.add(new_quiz)
    db.session.commit()
    for q in data['questions']:
        correct_option_index = int(q['correct'][-1]) - 1  # "op3" -> 2
        correct_value = q['options'][correct_option_index]
    
        new_question = Question(
        quiz_id=new_quiz.id,
        statement=q['statement'],
        op1=q['options'][0],
        op2=q['options'][1],
        op3=q['options'][2],
        op4=q['options'][3],
        correct=correct_value,  # Store the actual value!
        difficulty=q['difficulty']
    )
        db.session.add(new_question)

    
    db.session.commit()
    return jsonify({'message': 'Quiz added successfully'}), 201

@app.route('/api/subjects', methods=['GET'])
def get_subjects():
    search = request.args.get('search', '')
    subjects = Subject.query.filter(Subject.name.contains(search)).all()
    for i in subjects:
        print(i)
    return jsonify([{'id': s.id, 'name': s.name} for s in subjects])

# Get chapters for a subject
@app.route('/api/chapters', methods=['GET'])
def get_chapters():
    subject_id = request.args.get('subject_id')
    chapters = Chapter.query.filter_by(subject_id=subject_id).all()
    for i in chapters:
        print(i)
    
    return jsonify([{'id': c.id, 'name': c.name} for c in chapters])
@app.route("/api/chapters/<int:chapter_id>/quizzes", methods=["GET"])
def get_quizzes(chapter_id):
    try:
        quizzes = Quiz.query.filter_by(chapter_id=chapter_id).all()
        
        return jsonify([
            {
                "id": quiz.id,
                "name": quiz.name,
                "duration": quiz.duration,
                "chapter_id": quiz.chapter_id
            }
            for quiz in quizzes
        ])
    except Exception as e:
        print(f"Error fetching quizzes: {str(e)}")
        return jsonify({"error": "Internal Server Error"}), 500



@app.route('/api/questions', methods=['GET'])
def get_questions():
    quiz_id = request.args.get('quiz_id')
    questions = Question.query.filter_by(quiz_id=quiz_id).all()
    return jsonify([{'id': q.id, 'statement': q.statement} for q in questions])

@app.route('/api/subjects/<int:subject_id>', methods=['DELETE'])
def delete_subject(subject_id):
    print("ssupppp helooo")
    subject = Subject.query.get(subject_id)
    if subject:
        #Chapter.query.filter_by(subject_id=subject_id).delete()
        db.session.delete(subject)
        db.session.commit()
        return jsonify({'message': 'Subject deleted'})
    return jsonify({'error': 'Subject not found'}), 404

@app.route('/api/chapters/<int:chapter_id>', methods=['DELETE'])
def delete_chapter(chapter_id):
    chapter = Chapter.query.get(chapter_id)
    if not chapter:
        return jsonify({'error': 'Chapter not found'}), 404

    # Delete all quizzes associated with this chapter
    #Quiz.query.filter_by(chapter_id=chapter_id).delete()

    db.session.delete(chapter)
    db.session.commit()
    return jsonify({'message': 'Chapter deleted successfully'}), 200


@app.route('/api/quizzes/<int:quiz_id>', methods=['DELETE'])
def delete_quiz(quiz_id):
    quiz = Quiz.query.get(quiz_id)
    if quiz:
        db.session.delete(quiz)
        db.session.commit()
        return jsonify({'message': 'Quiz deleted'})
    return jsonify({'error': 'Quiz not found'}), 404

@app.route('/api/questions/<int:question_id>', methods=['DELETE'])
def delete_question(question_id):
    question = Question.query.get(question_id)
    if question:
        UserAnswer.query.filter_by(question_id=question_id).delete()

        Bookmark.query.filter_by(question_id=question_id).delete()
        db.session.delete(question)
        db.session.commit()
        return jsonify({'message': 'Question deleted'})
    return jsonify({'error': 'Question not found'}), 404

@app.route('/api/subjects/<int:subject_id>/chapters', methods=['GET'])
def get_subject_chapters(subject_id):
    chapters = Chapter.query.filter_by(subject_id=subject_id).all()
    for i in chapters:
        print(i)
    return jsonify([{'id': c.id, 'name': c.name, 'desc': c.desc} for c in chapters])


@app.route('/api/quizzes/<int:quiz_id>/questions', methods=['GET'])
def get_questions_for_quiz(quiz_id):
    quiz = Quiz.query.get(quiz_id)
    if not quiz:
        return jsonify({"error": "Quiz not found"}), 404

    questions = [
        {
            "id": q.id,
            "statement": q.statement,
            "op1": q.op1,
            "op2": q.op2,
            "op3": q.op3,
            "op4": q.op4,
            "correct": q.correct,
            "difficulty": q.difficulty
        }
        for q in quiz.questions
    ]

    return jsonify(questions)

@app.route('/api/subjects/<int:subject_id>', methods=['PUT'])
def update_subject(subject_id):
    data = request.json
    subject = Subject.query.get(subject_id)
    
    if not subject:
        return jsonify({'error': 'Subject not found'}), 404
    
    subject.name = data.get('name', subject.name)
    db.session.commit()
    
    return jsonify({'message': 'Updated successfully', 'updated_subject': {'id': subject.id, 'name': subject.name}})


@app.route('/api/chapters/<int:chapter_id>', methods=['PUT'])
def update_chapter(chapter_id):
    data = request.json
    chapter = Chapter.query.get(chapter_id)
    if chapter:
        chapter.name = data.get('name', chapter.name)
        chapter.desc = data.get('desc', chapter.desc)
        db.session.commit()
        return jsonify({'message': 'Updated successfully'})
    return jsonify({'error': 'Chapter not found'}), 404

@app.route('/api/quizzes/<int:quiz_id>', methods=['PUT'])
def update_quiz(quiz_id):
    data = request.json
    quiz = Quiz.query.get(quiz_id)
    if quiz:
        quiz.name = data.get('name', quiz.name)
        quiz.duration = data.get('duration', quiz.duration)
        db.session.commit()
        return jsonify({'message': 'Updated successfully'})
    return jsonify({'error': 'Quiz not found'}), 404

@app.route('/api/questions/<int:question_id>', methods=['PUT'])
def update_question(question_id):
    data = request.json
    question = Question.query.get(question_id)
    if question:
        question.statement = data.get('statement', question.statement)
        question.op1 = data.get('op1', question.op1)
        question.op2 = data.get('op2', question.op2)
        question.op3 = data.get('op3', question.op3)
        question.op4 = data.get('op4', question.op4)
        question.correct = data.get('correct', question.correct)
        question.difficulty = data.get('difficulty', question.difficulty)
        db.session.commit()
        return jsonify({'message': 'Updated successfully'})
    return jsonify({'error': 'Question not found'}), 404

# Fetch questions for a quiz
@app.route('/api/quizzes/<int:quiz_id>/question', methods=['GET'])
def get_quiz_questions(quiz_id):
    quiz = Quiz.query.get(quiz_id)
    if not quiz:
        return jsonify({"error": "Quiz not found"}), 404

    questions = Question.query.filter_by(quiz_id=quiz_id).all()
    questions_data = [
        {
            "id": q.id,
            "statement": q.statement,
            "op1": q.op1,
            "op2": q.op2,
            "op3": q.op3,
            "op4": q.op4,
            "difficulty": q.difficulty
        }
        for q in questions
    ]

    return jsonify({
        "quiz_name": quiz.name,
        "duration": quiz.duration,  # Send duration in minutes
        "questions": questions_data
    })


# Submit quiz answers
@app.route('/api/quizzes/<int:quiz_id>/submit', methods=['POST'])
def submit_quiz(quiz_id):
    data = request.json
    user_id = data.get("user_id")  # Assume user_id is sent from frontend
    answers = data.get("answers", {})
    print(f"User ID: {user_id}")


    quiz = Quiz.query.get(quiz_id)
    if not quiz:
        return jsonify({"error": "Quiz not found"}), 404

    # Create a Score entry for the user
    print(f"User ID: {user_id}")

    score_entry = Score(user_id=user_id, quiz_id=quiz_id)
    print(f"User ID: {user_id}")

    db.session.add(score_entry)
    db.session.commit()  # Commit first to get score_id

    correct_answers = 0
    total_questions = 0

    for question_id, selected_option in answers.items():
        question = Question.query.get(question_id)
        if question:
            total_questions += 1
            if selected_option == question.correct:
                correct_answers += 1

            # Store user's answer in UserAnswer table
            user_answer = UserAnswer(
                question_id=question_id,
                user_id=user_id,
                score_id=score_entry.id,
                selected_option=selected_option 
            )
            db.session.add(user_answer)

    db.session.commit()

    return jsonify({
        "score_id": score_entry.id,
        "total_questions": total_questions,
        "correct_answers": correct_answers,
        "message": "Quiz submitted successfully!"
    })

@app.route('/api/scores/<int:score_id>', methods=['GET'])
def get_score_details(score_id):
    score = Score.query.get(score_id)
    if not score:
        return jsonify({"error": "Score not found"}), 404

    quiz = Quiz.query.get(score.quiz_id)
    if not quiz:
        return jsonify({"error": "Quiz not found"}), 404

    user_answers = UserAnswer.query.filter_by(score_id=score.id).all()

    correct_answers = 0
    total_questions = len(user_answers)
    difficulty_distribution = {"easy": 0, "medium": 0, "hard": 0}
    question_data = []

    for ua in user_answers:
        question = Question.query.get(ua.question_id)
        if question:
            is_correct = ua.selected_option == question.correct
            if is_correct:
                correct_answers += 1

            difficulty_distribution[question.difficulty.lower()] += 1

            question_data.append({
                "id": question.id,
                "statement": question.statement,
                "difficulty": question.difficulty,
                "op1": question.op1,
                "op2": question.op2,
                "op3": question.op3,
                "op4": question.op4,
                "correct_answer": question.correct,
                "user_answer": ua.selected_option,
                "is_correct": is_correct
            })

    score_percentage = round((correct_answers / total_questions) * 100, 2) if total_questions > 0 else 0

    return jsonify({
        "quiz_name": quiz.name,
        "total_questions": total_questions,
        "correct_answers": correct_answers,
        "score": score_percentage,
        "difficulty_distribution": difficulty_distribution,
        "questions": question_data
    })

@app.route('/api/quiz_summary', methods=['GET'])
@login_required
def quiz_summary():
    user_id = current_user.id
    user = User.query.get_or_404(user_id)

    summary = []
    for subj in Subject.query.all():
        subject_entry = {"id": subj.id, "name": subj.name, "chapters": []}
        for ch in subj.chapters:
            chapter_entry = {"id": ch.id, "name": ch.name, "quizzes": []}
            for qz in ch.quizzes:
                scores = Score.query.filter_by(user_id=user_id, quiz_id=qz.id).order_by(Score.created_at.desc()).all()
                if not scores: continue
                attempts = [{
                    "score": sum(ua.selected_option == Question.query.get(ua.question_id).correct for ua in sc.user_answers)*100//len(qz.questions),
                    "date": sc.created_at.strftime("%Y-%m-%d %H:%M")
                } for sc in scores]
                chapter_entry["quizzes"].append({
                    "id": qz.id,
                    "name": qz.name,
                    "best_score": max(a["score"] for a in attempts),
                    "last_score": attempts[0]["score"],
                    "attempts": attempts
                })
            if chapter_entry["quizzes"]:
                subject_entry["chapters"].append(chapter_entry)
        if subject_entry["chapters"]:
            summary.append(subject_entry)

    return jsonify({"user": user.username, "summary": summary})



@app.route('/api/profile', methods=['GET', 'PUT'])
@login_required
def profile():
    user = current_user

    if request.method == 'GET':
        # Only return user data, don't parse JSON
        return jsonify({
            'f_name': user.f_name,
            'l_name': user.l_name,
            'username': user.username,
            'email': user.email,
            'p_no': user.p_no,
            'address': user.address,
            'dob': user.dob.isoformat() if user.dob else None,
            'qualifications': user.qualifications
        }), 200

    if request.method == 'PUT':
        data = request.get_json()
        # Phone number conflict check
        if 'p_no' in data and data['p_no'] != user.p_no:
            existing_user = User.query.filter(
                User.p_no == data['p_no'],
                User.id != user.id
            ).first()
            if existing_user:
                return jsonify({"message": "Phone number already in use"}), 409

        # Update other fields
        user.f_name = data.get('f_name', user.f_name)
        user.l_name = data.get('l_name', user.l_name)
        user.username = data.get('username', user.username)
        user.email = data.get('email', user.email)
        user.p_no = data.get('p_no', user.p_no)
        user.address = data.get('address', user.address)
        user.qualifications = data.get('qualifications', user.qualifications)
        # Handle date conversion
        if data.get('dob'):
            user.dob = datetime.fromisoformat(data['dob'])
        else:
            user.dob = None

        try:
            db.session.commit()
            return jsonify({"message": "Profile updated successfully"}), 200
        except IntegrityError as e:
            db.session.rollback()
            return jsonify({"message": "Database error: " + str(e)}), 400
@app.route('/api/change_password', methods=['POST', 'OPTIONS'])
@login_required
def change_password():
    if request.method == 'OPTIONS':
        return '', 200
        
    data = request.get_json()
    user = current_user
    
    if not check_password_hash(user.password, data['current_password']):
        return jsonify({"message": "Current password is incorrect"}), 401
    
    # Remove the confirm_password check since frontend handles it
    user.password = generate_password_hash(data['new_password'])
    db.session.commit()
    
    return jsonify({"message": "Password updated successfully"}), 200

@app.route('/api/bookmarks', methods=['GET'])
@login_required
def get_bookmarks():
    user = current_user
    bookmarks = Bookmark.query.filter_by(user_id=user.id).all()
    return jsonify([{
        'question_id': b.question_id,
        'question': b.question.statement,
        'created_at': b.created_at.isoformat()
    } for b in bookmarks]), 200

@app.route('/api/bookmark', methods=['POST'])
@login_required
def toggle_bookmark():
    user = current_user
    data = request.get_json()
    question_id = data.get('question_id')
    
    existing = Bookmark.query.filter_by(
        user_id=user.id, 
        question_id=question_id
    ).first()

    if existing:
        db.session.delete(existing)
        action = 'removed'
    else:
        new_bookmark = Bookmark(user_id=user.id, question_id=question_id)
        db.session.add(new_bookmark)
        action = 'bookmarked'
    
    db.session.commit()
    return jsonify({'message': f'Bookmark {action}', 'action': action}), 200


@app.route('/api/bookmarks/structured', methods=['GET'])
@login_required
def get_structured_bookmarks():
    user = current_user

    # Get all bookmarks for this user, eager-load related objects for efficiency
    bookmarks = (
        Bookmark.query
        .filter_by(user_id=user.id)
        .join(Bookmark.question)
        .join(Question.quiz)
        .join(Quiz.chapter)
        .join(Chapter.subject)
        .all()
    )

    # Build nested structure: subject -> chapter -> quiz -> questions
    structured = {}
    for bm in bookmarks:
        q = bm.question
        quiz = q.quiz
        chapter = quiz.chapter
        subject = chapter.subject

        subj_id = subject.id
        chap_id = chapter.id
        quiz_id = quiz.id

        # Subject
        if subj_id not in structured:
            structured[subj_id] = {
                "subject_id": subj_id,
                "subject_name": subject.name,
                "chapters": {}
            }
        # Chapter
        if chap_id not in structured[subj_id]["chapters"]:
            structured[subj_id]["chapters"][chap_id] = {
                "chapter_id": chap_id,
                "chapter_name": chapter.name,
                "quizzes": {}
            }
        # Quiz
        if quiz_id not in structured[subj_id]["chapters"][chap_id]["quizzes"]:
            structured[subj_id]["chapters"][chap_id]["quizzes"][quiz_id] = {
                "quiz_id": quiz_id,
                "quiz_name": quiz.name,
                "questions": []
            }
        # Question
        structured[subj_id]["chapters"][chap_id]["quizzes"][quiz_id]["questions"].append({
            "question_id": q.id,
            "statement": q.statement
        })

    # Convert nested dicts to lists for frontend
    result = []
    for subj in structured.values():
        subj["chapters"] = list(subj["chapters"].values())
        for chap in subj["chapters"]:
            chap["quizzes"] = list(chap["quizzes"].values())
        result.append(subj)

    return jsonify(result), 200



@app.route('/api/support', methods=['POST'])
@login_required
def submit_support_request():
    data = request.get_json()
    subject = data.get('subject')
    description = data.get('description')

    if not subject or not description:
        return jsonify({'message': 'Subject and description are required.'}), 400

    # TODO: Save support request to database (optional)
    # Example:
    # support = SupportRequest(user_id=current_user.id, subject=subject, description=description)
    # db.session.add(support)
    # db.session.commit()

    return jsonify({'message': 'Support request submitted successfully.'}), 200


@app.route('/api/admin/students', methods=['GET','OPTIONS'])
@login_required
@roles_required('admin')
def get_students():
    print("adminnnnnnnn")
    students = User.query.join(User.roles).filter(Role.name == 'student').all()
    result = []
    for u in students:
        scores = Score.query.filter_by(user_id=u.id).all()
        quiz_info = []
        highest_score = 0
        for sc in scores:
            total = len(sc.user_answers)
            correct = sum(
                1 for ua in sc.user_answers
                if ua.selected_option == Question.query.get(ua.question_id).correct
            )
            percent = round((correct / total) * 100, 2) if total else 0
            highest_score = max(highest_score, percent)
            quiz_info.append({
                "quiz_id": sc.quiz_id,
                "quiz_name": Quiz.query.get(sc.quiz_id).name,
                "score": percent,
            })
        result.append({
            "id": u.id,
            "name": f"{u.f_name} {u.l_name}",
            "email": u.email,
            "phone": u.p_no,
            "dob": u.dob.strftime("%d/%m/%Y") if u.dob else "",
            "qualification": u.qualifications,
            "active": u.active,
            "highest_score": highest_score,
            "quiz_count": len(scores),
            "quiz_info": quiz_info,
        })
    
  



    return jsonify({"students": result})

@app.route('/api/admin/students/<int:student_id>/details', methods=['GET'])
@login_required
@roles_required('admin')
def student_details(student_id):
    u = User.query.get_or_404(student_id)
    scores = Score.query.filter_by(user_id=u.id).all()
    quiz_info = []
    highest_score = 0
    for sc in scores:
        total = len(sc.user_answers)
        correct = sum(
            1 for ua in sc.user_answers
            if ua.selected_option == Question.query.get(ua.question_id).correct
        )
        percent = round((correct / total) * 100, 2) if total else 0
        highest_score = max(highest_score, percent)
        quiz_info.append({
            "quiz_id": sc.quiz_id,
            "quiz_name": Quiz.query.get(sc.quiz_id).name,
            "score": percent,
        })
    data = {
        "id": u.id,
        "name": f"{u.f_name} {u.l_name}",
        "email": u.email,
        "phone": u.p_no,
        "dob": u.dob.strftime("%d/%m/%Y") if u.dob else "",
        "qualification": u.qualifications,
        "active": u.active,
        "highest_score": highest_score,
        "quiz_count": len(scores),
        "quiz_info": quiz_info,
    }
    return jsonify(data)

@app.route('/api/admin/students/<int:student_id>', methods=['DELETE'])
@login_required
@roles_required('admin')
def delete_student(student_id):
    u = User.query.get_or_404(student_id)
    db.session.delete(u)
    db.session.commit()
    return jsonify({"message": "Student deleted"})




@app.route('/api/admin/stats', methods=['GET'])
@login_required
@roles_required('admin')
def get_admin_stats():
    # Student statistics
    total_students = User.query.filter(User.roles.any(Role.name == 'student')).count()
    inactive_students = User.query.filter(User.roles.any(Role.name == 'student'), User.active == False).count()
    active_students = total_students - inactive_students

    # Quiz statistics
    active_quizzes = Quiz.query.count()

    # Score calculations
    all_scores = []
    for score in Score.query.all():
        correct = sum(1 for ua in score.user_answers if ua.selected_option == ua.question.correct)
        total = len(score.user_answers)
        if total > 0:
            all_scores.append((correct / total) * 100)
    avg_score = round(sum(all_scores) / len(all_scores), 2) if all_scores else 0

    # Monthly performance
    monthly_data = defaultdict(list)
    six_months_ago = datetime.utcnow() - timedelta(days=180)
    
    for score in Score.query.filter(Score.created_at >= six_months_ago):
        month = score.created_at.strftime('%b %Y')
        correct = sum(1 for ua in score.user_answers if ua.selected_option == ua.question.correct)
        total = len(score.user_answers)
        if total > 0:
            monthly_data[month].append((correct / total) * 100)
    
    monthly_performance = {
        'labels': [],
        'data': []
    }
    for month in sorted(monthly_data.keys()):
        monthly_performance['labels'].append(month)
        monthly_performance['data'].append(round(sum(monthly_data[month]) / len(monthly_data[month]), 2))

    # Subject performance
    subject_scores = defaultdict(list)
    for quiz in Quiz.query.all():
        subject = quiz.chapter.subject.name if quiz.chapter and quiz.chapter.subject else 'Unknown'
        for score in quiz.scores:
            correct = sum(1 for ua in score.user_answers if ua.selected_option == ua.question.correct)
            total = len(score.user_answers)
            if total > 0:
                subject_scores[subject].append((correct / total) * 100)
    
    subject_performance = {
        'labels': [],
        'data': []
    }
    for subject, scores in subject_scores.items():
        subject_performance['labels'].append(subject)
        subject_performance['data'].append(round(sum(scores) / len(scores), 2))

    # Quiz attempts
    quiz_attempts = defaultdict(int)
    for quiz in Quiz.query.all():
        quiz_attempts[quiz.name] = len(quiz.scores)
    
    return jsonify({
        'total_students': total_students,
        'inactive_students': inactive_students,
        'active_students': active_students,
        'active_quizzes': active_quizzes,
        'avg_score': avg_score,
        'monthly_performance': monthly_performance,
        'subject_performance': subject_performance,
        'quiz_attempts': {
            'labels': list(quiz_attempts.keys()),
            'data': list(quiz_attempts.values())
        }
    })



@app.route('/api/admin/notify', methods=['POST'])
@login_required
@roles_required('admin')
def send_notification():
    data = request.get_json()
    recipient_type = data.get('recipient_type')
    subject = data.get('subject')
    message = data.get('message')
    student_email = data.get('student_email')  # for specific student


    if not subject or not message:
        return jsonify({'message': 'Subject and message are required.'}), 400


    # Prepare recipients based on type
    recipients = []

    if recipient_type == "all":
        # Get all users who have 'student' role
        recipients = User.query.join(User.roles).filter(Role.name == 'student').all()

    elif recipient_type == "student":
        if not student_email:
            return jsonify({'message': 'Student email required.'}), 400
        recipient_user = User.query.filter_by(email=student_email).first()
        if not recipient_user:
            return jsonify({'message': f'No student found with email {student_email}'}), 404
        recipients = [recipient_user]

    elif recipient_type == "low_score":
        # Students with average score less than 40
        all_students = User.query.join(User.roles).filter(Role.name == 'student').all()
        for user in all_students:
            scores = Score.query.filter_by(user_id=user.id).all()
            if not scores:
                continue
            # Calculate average percentage score across quizzes
            total_percentage = 0
            count = 0
            for s in scores:
                if not s.user_answers:
                    continue 
                correct_count = sum(
                    1 for ua in s.user_answers if ua.selected_option == ua.question.correct
                )
                total_questions = len(s.user_answers)
                percentage = (correct_count / total_questions) * 100
                total_percentage += percentage
                count += 1
            avg_score = total_percentage / count if count > 0 else 0

            if avg_score < 40:
                recipients.append(user)
    else:
        return jsonify({'message': 'Invalid recipient type.'}), 400


    # Create a notification for each recipient
    for user in recipients:
        notification = Notification(
            sender_id=current_user.id,
            recipient_id=user.id,
            subject=subject,
            message=message,
            recipient_type=recipient_type,
            status='sent'
        )
        db.session.add(notification)

    db.session.commit()

    return jsonify({'message': f'Notification sent to {len(recipients)} student(s).'})




@app.route('/api/student/notifications', methods=['GET'])
@login_required
def get_student_notifications():
    # Show notifications sent to all OR this student specifically
    notifications = Notification.query.filter(
        (Notification.recipient_type == 'all') |
        (Notification.recipient_id == current_user.id)
    ).order_by(Notification.sent_at.desc()).all()

    result = []
    for n in notifications:
        result.append({
            "id": n.id,
            "subject": n.subject,
            "message": n.message,
            "sent_at": n.sent_at.strftime('%d %b %Y, %I:%M %p'),
            "sender": f"{n.sender.f_name or ''} {n.sender.l_name or ''}".strip() or "Admin"
        })
    return jsonify(result)


@app.route('/api/admin/export-csv', methods=['POST'])
@login_required 
@roles_required('admin')
def export_csv():
    print("Export route hit")
    users = User.query.all()
    output = StringIO()
    writer = csv.writer(output)
    # Write CSV header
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
    # Convert StringIO to BytesIO for send_file
    mem = BytesIO()
    mem.write(output.getvalue().encode('utf-8'))
    mem.seek(0)
    return send_file(
        mem,
        mimetype='text/csv',
        as_attachment=True,
        download_name='user_report.csv'
    )


if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(host='localhost',port=5000, debug=True)
