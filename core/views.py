from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from students.models import Student
from teachers.models import Teacher
from courses.models import Course, Subject
from notices.models import Notice
from fees.models import FeePayment
from attendance.models import Attendance


def landing(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    return redirect('login')


def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            messages.success(request, f'Welcome back, {user.get_full_name() or user.username}!')
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password.')
    return render(request, 'login.html')


def logout_view(request):
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('login')


@login_required
def dashboard(request):
    user = request.user
    role = 'admin'
    if hasattr(user, 'profile'):
        role = user.profile.role

    context = {
        'role': role,
        'total_students': Student.objects.filter(is_active=True).count(),
        'total_teachers': Teacher.objects.filter(is_active=True).count(),
        'total_courses': Course.objects.count(),
        'total_subjects': Subject.objects.count(),
        'recent_notices': Notice.objects.order_by('-created_at')[:5],
        'pending_fees': FeePayment.objects.filter(status='pending').count(),
        'today': timezone.now().date(),
    }

    if role == 'student':
        try:
            student = Student.objects.get(user=user)
            context['student'] = student
            context['my_attendance'] = Attendance.objects.filter(student=student).order_by('-date')[:10]
        except Student.DoesNotExist:
            pass
    elif role == 'teacher':
        try:
            teacher = Teacher.objects.get(user=user)
            context['teacher'] = teacher
        except Teacher.DoesNotExist:
            pass

    return render(request, 'dashboard.html', context)
