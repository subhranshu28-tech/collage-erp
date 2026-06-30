from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.utils import timezone
from datetime import date, timedelta
import random


class Command(BaseCommand):
    help = 'Create demo data for College ERP'

    def handle(self, *args, **kwargs):
        self.stdout.write('Creating demo data...')

        # Admin user
        if not User.objects.filter(username='admin').exists():
            admin = User.objects.create_superuser('admin', 'admin@college.edu', 'admin123')
            admin.first_name = 'System'
            admin.last_name = 'Administrator'
            admin.save()
            from core.models import UserProfile
            UserProfile.objects.get_or_create(user=admin, defaults={'role': 'admin'})
            self.stdout.write(self.style.SUCCESS('✓ Admin user created (admin/admin123)'))

        # Departments
        from courses.models import Department, Course, Subject
        depts = [
            ('Computer Science', 'CS'),
            ('Information Technology', 'IT'),
            ('Electronics', 'EC'),
            ('Mechanical', 'ME'),
        ]
        dept_objs = {}
        for name, code in depts:
            d, _ = Department.objects.get_or_create(code=code, defaults={'name': name})
            dept_objs[code] = d
        self.stdout.write(self.style.SUCCESS('✓ Departments created'))

        # Courses
        courses_data = [
            ('Bachelor of Computer Science', 'BCS', 'CS', 3),
            ('Bachelor of Information Technology', 'BIT', 'IT', 3),
            ('Bachelor of Electronics Engineering', 'BEE', 'EC', 4),
        ]
        course_objs = {}
        for name, code, dept_code, duration in courses_data:
            c, _ = Course.objects.get_or_create(code=code, defaults={
                'name': name, 'department': dept_objs[dept_code], 'duration_years': duration
            })
            course_objs[code] = c
        self.stdout.write(self.style.SUCCESS('✓ Courses created'))

        # Subjects
        subjects_data = [
            ('Mathematics I', 'MATH101', 'BCS', 1, 4),
            ('Programming Fundamentals', 'PROG101', 'BCS', 1, 4),
            ('Computer Organization', 'CO101', 'BCS', 1, 3),
            ('Data Structures', 'DS201', 'BCS', 2, 4),
            ('Database Management', 'DBMS201', 'BCS', 2, 4),
            ('Operating Systems', 'OS301', 'BCS', 3, 4),
            ('Web Technologies', 'WT301', 'BCS', 3, 3),
            ('Software Engineering', 'SE401', 'BCS', 4, 4),
            ('Web Development', 'WD101', 'BIT', 1, 4),
            ('Network Fundamentals', 'NF101', 'BIT', 1, 3),
        ]
        subject_objs = []
        for name, code, course_code, sem, credits in subjects_data:
            s, _ = Subject.objects.get_or_create(code=code, defaults={
                'name': name, 'course': course_objs[course_code], 'semester': sem, 'credits': credits
            })
            subject_objs.append(s)
        self.stdout.write(self.style.SUCCESS('✓ Subjects created'))

        # Teachers
        from teachers.models import Teacher
        from core.models import UserProfile
        teachers_data = [
            ('T001', 'Rajesh', 'Kumar', 'rajesh@college.edu', '9876543201', 'M', 'Ph.D Computer Science', 'CS', 12),
            ('T002', 'Priya', 'Sharma', 'priya@college.edu', '9876543202', 'F', 'M.Tech IT', 'IT', 8),
            ('T003', 'Amit', 'Patel', 'amit@college.edu', '9876543203', 'M', 'M.Sc Mathematics', 'CS', 15),
            ('T004', 'Sunita', 'Verma', 'sunita@college.edu', '9876543204', 'F', 'M.Tech EC', 'EC', 10),
        ]
        teacher_objs = []
        for emp_id, fn, ln, email, phone, gender, qual, dept_code, exp in teachers_data:
            if not Teacher.objects.filter(employee_id=emp_id).exists():
                user = User.objects.create_user(
                    username=emp_id.lower(), email=email, password='teacher@123',
                    first_name=fn, last_name=ln
                )
                UserProfile.objects.get_or_create(user=user, defaults={'role': 'teacher'})
                t = Teacher.objects.create(
                    user=user, employee_id=emp_id, first_name=fn, last_name=ln,
                    email=email, phone=phone, gender=gender,
                    date_of_birth=date(1980, random.randint(1, 12), random.randint(1, 28)),
                    address='College Road, City - 400001',
                    department=dept_objs[dept_code], qualification=qual,
                    experience_years=exp, salary=random.randint(40000, 80000)
                )
                teacher_objs.append(t)
                # Assign subjects
                t.subjects.set(subject_objs[:3])
            else:
                teacher_objs.append(Teacher.objects.get(employee_id=emp_id))
        self.stdout.write(self.style.SUCCESS('✓ Teachers created'))

        # Students
        from students.models import Student
        blood_groups = ['A+', 'B+', 'O+', 'AB+', 'A-', 'B-']
        first_names = ['Arjun', 'Deepa', 'Karan', 'Neha', 'Rohit', 'Priya', 'Vikram', 'Anita', 'Suresh', 'Kavita',
                       'Manish', 'Pooja', 'Rahul', 'Ritu', 'Sanjay', 'Smita', 'Vijay', 'Usha', 'Anil', 'Geeta']
        last_names = ['Sharma', 'Verma', 'Patel', 'Singh', 'Kumar', 'Gupta', 'Mehta', 'Shah', 'Joshi', 'Yadav']
        student_objs = []
        for i in range(1, 21):
            roll = f'BCS2024{i:03d}'
            if not Student.objects.filter(roll_number=roll).exists():
                fn = random.choice(first_names)
                ln = random.choice(last_names)
                email = f'student{i}@college.edu'
                user = User.objects.create_user(
                    username=roll.lower(), email=email, password='student@123',
                    first_name=fn, last_name=ln
                )
                UserProfile.objects.get_or_create(user=user, defaults={'role': 'student'})
                s = Student.objects.create(
                    user=user, roll_number=roll, first_name=fn, last_name=ln,
                    email=email, phone=f'98765{i:05d}',
                    gender=random.choice(['M', 'F']),
                    date_of_birth=date(2003, random.randint(1, 12), random.randint(1, 28)),
                    blood_group=random.choice(blood_groups),
                    address=f'{i}, Student Colony, City - 400001',
                    course=course_objs['BCS'], year=random.randint(1, 3),
                    semester=random.randint(1, 6),
                    guardian_name=f'Parent of {fn}', guardian_phone=f'87654{i:05d}'
                )
                student_objs.append(s)
            else:
                student_objs.append(Student.objects.get(roll_number=roll))
        self.stdout.write(self.style.SUCCESS('✓ 20 Students created'))

        # Attendance records
        from attendance.models import Attendance
        today = date.today()
        sem1_subjects = [s for s in subject_objs if s.semester == 1 and s.course.code == 'BCS']
        for i in range(10):
            att_date = today - timedelta(days=i)
            for subject in sem1_subjects[:3]:
                for student in student_objs[:10]:
                    Attendance.objects.get_or_create(
                        student=student, subject=subject, date=att_date,
                        defaults={'status': random.choice(['present', 'present', 'present', 'absent'])}
                    )
        self.stdout.write(self.style.SUCCESS('✓ Attendance records created'))

        # Exams & results
        from exams.models import Exam, ExamResult
        if not Exam.objects.filter(name='Mid Term Exam 2024').exists():
            exam = Exam.objects.create(
                name='Mid Term Exam 2024',
                exam_type='midterm',
                course=course_objs['BCS'],
                semester=1,
                date=today - timedelta(days=30),
                total_marks=100,
                passing_marks=40
            )
            for subject in sem1_subjects[:3]:
                for student in student_objs[:10]:
                    marks = random.randint(30, 100)
                    ExamResult.objects.get_or_create(
                        exam=exam, student=student, subject=subject,
                        defaults={'marks_obtained': marks}
                    )
        self.stdout.write(self.style.SUCCESS('✓ Exam results created'))

        # Fee structures
        from fees.models import FeeStructure, FeePayment
        fee_types = [
            ('Tuition Fee Sem 1', 'tuition', 25000),
            ('Exam Fee', 'exam', 1500),
            ('Library Fee', 'library', 500),
            ('Sports Fee', 'sports', 300),
        ]
        fee_structs = []
        for name, ftype, amount in fee_types:
            fs, _ = FeeStructure.objects.get_or_create(
                name=name, defaults={'fee_type': ftype, 'amount': amount, 'academic_year': '2024-2025'}
            )
            fee_structs.append(fs)

        for student in student_objs[:10]:
            for fs in fee_structs[:2]:
                FeePayment.objects.get_or_create(
                    student=student, fee_structure=fs,
                    defaults={
                        'amount_due': fs.amount,
                        'amount_paid': random.choice([0, fs.amount, fs.amount // 2]),
                        'due_date': today + timedelta(days=30),
                        'status': random.choice(['pending', 'paid', 'partial'])
                    }
                )
        self.stdout.write(self.style.SUCCESS('✓ Fee records created'))

        # Notices
        from notices.models import Notice
        notices = [
            ('Welcome to Academic Year 2024-25', 'Welcome all students and faculty to the new academic year. Classes commence from 1st July 2024.', 'high', 'all'),
            ('Mid Term Exam Schedule Released', 'Mid term exams will be held from 15th August to 25th August. Admit cards will be issued next week.', 'urgent', 'students'),
            ('Faculty Meeting', 'All faculty members are requested to attend the meeting on Friday at 3 PM in the Conference Hall.', 'high', 'teachers'),
            ('Library Book Return Reminder', 'All students are reminded to return library books before 30th June to avoid fine charges.', 'medium', 'students'),
            ('Sports Day Announcement', 'Annual Sports Day will be held on 20th September. Interested students can register with the Sports Department.', 'low', 'all'),
        ]
        admin_user = User.objects.get(username='admin')
        for title, content, priority, audience in notices:
            Notice.objects.get_or_create(
                title=title,
                defaults={'content': content, 'priority': priority, 'target_audience': audience, 'created_by': admin_user}
            )
        self.stdout.write(self.style.SUCCESS('✓ Notices created'))

        # Timetable
        from timetable.models import TimeSlot
        timetable_data = [
            (1, '09:00', '10:00', 'BCS', 1, 'MATH101'),
            (1, '10:00', '11:00', 'BCS', 1, 'PROG101'),
            (1, '11:00', '12:00', 'BCS', 1, 'CO101'),
            (2, '09:00', '10:00', 'BCS', 1, 'PROG101'),
            (2, '10:00', '11:00', 'BCS', 1, 'MATH101'),
            (3, '09:00', '10:00', 'BCS', 1, 'CO101'),
            (3, '11:00', '12:00', 'BCS', 1, 'PROG101'),
            (4, '09:00', '10:00', 'BCS', 1, 'MATH101'),
            (5, '10:00', '11:00', 'BCS', 1, 'PROG101'),
        ]
        rooms = ['Room 101', 'Room 102', 'Lab 201', 'Room 103']
        for day, start, end, course_code, sem, sub_code in timetable_data:
            try:
                sub = Subject.objects.get(code=sub_code)
                TimeSlot.objects.get_or_create(
                    day=day, start_time=start, course=course_objs[course_code], semester=sem,
                    defaults={
                        'end_time': end, 'subject': sub,
                        'teacher': teacher_objs[0] if teacher_objs else None,
                        'room': random.choice(rooms)
                    }
                )
            except Subject.DoesNotExist:
                pass
        self.stdout.write(self.style.SUCCESS('✓ Timetable created'))

        self.stdout.write('\n' + self.style.SUCCESS('=' * 50))
        self.stdout.write(self.style.SUCCESS('🎓 Demo data created successfully!'))
        self.stdout.write(self.style.SUCCESS('=' * 50))
        self.stdout.write('\nLogin credentials:')
        self.stdout.write('  Admin   → admin / admin123')
        self.stdout.write('  Teacher → t001  / teacher@123')
        self.stdout.write('  Student → bcs2024001 / student@123')
        self.stdout.write('\nRun: python manage.py runserver')
