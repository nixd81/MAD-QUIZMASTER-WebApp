# 📝 Quiz Master – V2  
### Modern Application Development II (MAD II)

**Student Name:** Nirmit Desai  
**Project:** Quiz Master – V2  
**Course:** Modern Application Development II  
**Institute:** IIT Madras (Online Degree Program)

---

## 📌 Project Overview

**Quiz Master – V2** is a multi-user exam preparation platform designed to help users practice quizzes across multiple subjects and chapters. The application supports **one administrator (Quiz Master)** and multiple **users**.

The system allows:
- Admins to manage subjects, chapters, quizzes, and questions
- Users to attempt timed quizzes and view scores
- Background jobs for reminders, reports, and data exports
- Performance optimization using caching and async processing

All components are designed to run **locally**, as required by the course.

---

## 🎯 Problem Statement

Design and implement a quiz-based exam preparation platform that:
- Supports role-based access (Admin and User)
- Allows structured quiz creation and management
- Tracks quiz attempts and scores
- Uses background jobs for reminders and reporting
- Ensures performance through caching

---

## 🧑‍💼 User Roles

### 🔑 Admin (Quiz Master)

- Single superuser (no registration)
- Pre-created during database initialization
- Admin dashboard access
- Create, edit, and delete:
  - Subjects
  - Chapters
  - Quizzes
  - MCQ questions (single correct option)
- Search users, subjects, and quizzes
- View summary charts and reports
- Trigger CSV exports (async)

---

### 🧑‍💻 User

- Register and login
- View available subjects and chapters
- Attempt quizzes with a timer
- View quiz history and scores
- Access summary charts
- Trigger CSV export of completed quizzes (async)

---

## 📘 Core Entities

### User
- `id` (PK)
- `username` (email)
- `password`
- `full_name`
- `qualification`
- `dob`

### Subject
- `id` (PK)
- `name`
- `description`

### Chapter
- `id` (PK)
- `subject_id` (FK)
- `name`
- `description`

### Quiz
- `id` (PK)
- `chapter_id` (FK)
- `date_of_quiz`
- `time_duration (HH:MM)`
- `remarks`

### Question
- `id` (PK)
- `quiz_id` (FK)
- `question_statement`
- `option1`
- `option2`
- `option3`
- `option4`
- `correct_option`

### Score
- `id` (PK)
- `quiz_id` (FK)
- `user_id` (FK)
- `timestamp_of_attempt`
- `total_scored`

---

## ⚙️ Core Functionalities

### 1️⃣ Authentication
- Admin and User login
- Role-based access control
- Token/session-based authentication

---

### 2️⃣ Admin Dashboard
- Subject, chapter, and quiz management
- Question management (MCQs)
- User search and monitoring
- Summary charts

---

### 3️⃣ Quiz Management
- Create/edit/delete quizzes
- Set quiz duration and schedule
- Manage MCQ questions

---

### 4️⃣ User Dashboard
- Attempt quizzes with timer
- View past attempts
- Score tracking
- Summary analytics

---

## 🔄 Backend Jobs (Celery + Redis)

### 🕒 Scheduled Jobs

#### Daily Reminder
- Notifies users if:
  - A new quiz is created
  - User hasn’t attempted quizzes recently

#### Monthly Activity Report
- Generates HTML/PDF report
- Includes:
  - Quizzes attempted
  - Scores
  - Average score
  - Rankings
- Sent via email on the 1st of every month

---

### ⚡ Async Jobs (User/Admin Triggered)

- Export completed quizzes as CSV (User)
- Export user performance summary as CSV (Admin)
- Notification sent after job completion

---

## 🚀 Performance & Caching

- Redis used for caching frequently accessed data
- Cache expiry implemented
- Optimized API responses

---

## 🧱 Tech Stack

### Backend
- Flask (API)
- SQLite (Database)
- Redis (Caching & Broker)
- Celery (Background Jobs)

### Frontend
- Vue 3
- Vite
- Bootstrap (only CSS framework allowed)

---


