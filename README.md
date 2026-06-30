# 🎓 College ERP System

A full-featured Django-based College ERP (Enterprise Resource Planning) System.

---

## 🚀 Quick Setup (VS Code)

### 1. Create & Activate Virtual Environment
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Create Demo Data (Recommended)
```bash
python manage.py create_demo_data
```
This creates:
- Admin user, 4 teachers, 20 students
- Departments, courses, subjects
- Sample attendance, exams, fees, notices, timetable

### 5. Start Server
```bash
python manage.py runserver
```

Open → **http://127.0.0.1:8000/**

---

## 🔑 Login Credentials

| Role    | Username       | Password      |
|---------|----------------|---------------|
| Admin   | `admin`        | `admin123`    |
| Teacher | `t001`         | `teacher@123` |
| Student | `bcs2024001`   | `student@123` |

---

## ✨ Features

| Module | Features |
|--------|----------|
| 👨‍🎓 **Students** | Add/Edit/Delete, Profile, Roll Numbers, Guardian Info |
| 👨‍🏫 **Teachers** | Employee Management, Subject Assignment, Department |
| 📚 **Courses** | Departments, Courses, Subjects with Credits |
| 🗓️ **Attendance** | Mark Attendance, Reports, Percentage Tracking |
| 📝 **Exams & Marks** | Schedule Exams, Enter Marks, Auto Grade (A+→F) |
| 💰 **Fees** | Fee Structures, Payments, Collection, Balance Tracking |
| 📢 **Notice Board** | Post Notices, Priority Levels, Target Audience |
| 📅 **Timetable** | Weekly Schedule per Course/Semester |
| 📄 **Report Card** | Printable Report Cards per Student |
| 🔐 **Auth** | Role-based Login (Admin / Teacher / Student) |

---

## 🛠️ Tech Stack

- **Backend:** Python 3.x, Django 4.2
- **Frontend:** Bootstrap 5, Font Awesome 6, JavaScript
- **Database:** SQLite (switch to MySQL/PostgreSQL in production)

---

## 📁 Project Structure

```
college_erp/
├── college_erp/        # Project settings & URLs
├── core/               # Auth, User Profiles, Dashboard
├── students/           # Student Management
├── teachers/           # Teacher Management
├── courses/            # Courses, Subjects, Departments
├── attendance/         # Attendance Tracking
├── exams/              # Exams & Marks
├── fees/               # Fee Management
├── notices/            # Notice Board
├── timetable/          # Class Timetable
├── templates/          # All HTML Templates
├── static/             # CSS, JS, Images
├── requirements.txt
└── manage.py
```

---

## 🔧 Switch to MySQL (Optional)

In `college_erp/settings.py`, replace DATABASES with:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'college_erp',
        'USER': 'root',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```
Then: `pip install mysqlclient`

---

## 📸 Django Admin Panel

Access at: **http://127.0.0.1:8000/admin/**
Login with: `admin` / `admin123`

Full CRUD for all models available in Django admin.
