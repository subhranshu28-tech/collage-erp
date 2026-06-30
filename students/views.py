from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.db.models import Q
from functools import wraps
from .models import Student
from courses.models import Course
from exams.models import ExamResult
from attendance.models import Attendance
from fees.models import FeePayment


def admin_required(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('login')
        if not request.user.is_staff:
            role = getattr(getattr(request.user, 'profile', None), 'role', None)
            if role != 'admin':
                messages.error(request, 'Access denied.')
                return redirect('dashboard')
        return view_func(request, *args, **kwargs)
    return wrapper


@login_required
def student_list(request):
    query = request.GET.get('q', '')
    course_filter = request.GET.get('course', '')
    students = Student.objects.filter(is_active=True).select_related('course')
    if query:
        students = students.filter(
            Q(first_name__icontains=query) | Q(last_name__icontains=query) |
            Q(roll_number__icontains=query) | Q(email__icontains=query)
        )
    if course_filter:
        students = students.filter(course_id=course_filter)
    courses = Course.objects.all()
    return render(request, 'students/list.html', {
        'students': students, 'courses': courses,
        'query': query, 'course_filter': course_filter
    })


@login_required
def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)
    results = ExamResult.objects.filter(student=student).select_related('exam', 'subject').order_by('-exam__date')
    attendance = Attendance.objects.filter(student=student).order_by('-date')[:20]
    fees = FeePayment.objects.filter(student=student).order_by('-due_date')
    total_attendance = Attendance.objects.filter(student=student).count()
    present_count = Attendance.objects.filter(student=student, status='present').count()
    attendance_pct = round((present_count / total_attendance * 100), 1) if total_attendance else 0
    return render(request, 'students/detail.html', {
        'student': student, 'results': results,
        'attendance': attendance, 'fees': fees,
        'attendance_pct': attendance_pct
    })


from django.db import transaction

@login_required
@admin_required
def student_add(request):
    if request.method == 'POST':
        try:
            with transaction.atomic():
                username = request.POST['roll_number'].lower()
                user = User.objects.create_user(
                    username=username,
                    email=request.POST['email'],
                    password=request.POST.get('password', 'student@123'),
                    first_name=request.POST['first_name'],
                    last_name=request.POST['last_name'],
                )
                from core.models import UserProfile
                UserProfile.objects.create(user=user, role='student')
                student = Student.objects.create(
                    user=user,
                    roll_number=request.POST['roll_number'],
                    first_name=request.POST['first_name'],
                    last_name=request.POST['last_name'],
                    email=request.POST['email'],
                    phone=request.POST['phone'],
                    gender=request.POST['gender'],
                    date_of_birth=request.POST['date_of_birth'],
                    blood_group=request.POST.get('blood_group', ''),
                    address=request.POST['address'],
                    course_id=request.POST['course'],
                    year=request.POST['year'],
                    semester=request.POST['semester'],
                    guardian_name=request.POST.get('guardian_name', ''),
                    guardian_phone=request.POST.get('guardian_phone', ''),
                    photo=request.FILES.get('photo'),
                )
            messages.success(request, f'Student {student.get_full_name()} added successfully!')
            return redirect('student_list')
        except Exception as e:
            messages.error(request, f'Error: {str(e)}')
    courses = Course.objects.all()
    return render(request, 'students/form.html', {'courses': courses, 'action': 'Add'})


@login_required
@admin_required
def student_edit(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        try:
            student.first_name = request.POST['first_name']
            student.last_name = request.POST['last_name']
            student.email = request.POST['email']
            student.phone = request.POST['phone']
            student.gender = request.POST['gender']
            student.date_of_birth = request.POST['date_of_birth']
            student.blood_group = request.POST.get('blood_group', '')
            student.address = request.POST['address']
            student.course_id = request.POST['course']
            student.year = request.POST['year']
            student.semester = request.POST['semester']
            student.guardian_name = request.POST.get('guardian_name', '')
            student.guardian_phone = request.POST.get('guardian_phone', '')
            if request.FILES.get('photo'):
                student.photo = request.FILES['photo']
            student.save()
            messages.success(request, 'Student updated successfully!')
            return redirect('student_detail', pk=pk)
        except Exception as e:
            messages.error(request, f'Error: {str(e)}')
    courses = Course.objects.all()
    return render(request, 'students/form.html', {'student': student, 'courses': courses, 'action': 'Edit'})


@login_required
@admin_required
def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        student.is_active = False
        student.save()
        messages.success(request, 'Student deactivated successfully.')
        return redirect('student_list')
    return render(request, 'students/confirm_delete.html', {'student': student})


@login_required
def report_card(request, pk):
    student = get_object_or_404(Student, pk=pk)
    results = ExamResult.objects.filter(student=student).select_related('exam', 'subject')
    return render(request, 'students/report_card.html', {'student': student, 'results': results})
