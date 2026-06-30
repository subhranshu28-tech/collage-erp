from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.db.models import Q
from functools import wraps
from .models import Teacher
from courses.models import Department, Subject
from core.models import UserProfile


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
def teacher_list(request):
    query = request.GET.get('q', '')
    dept_filter = request.GET.get('dept', '')
    teachers = Teacher.objects.filter(is_active=True).select_related('department')
    if query:
        teachers = teachers.filter(
            Q(first_name__icontains=query) | Q(last_name__icontains=query) |
            Q(employee_id__icontains=query) | Q(email__icontains=query)
        )
    if dept_filter:
        teachers = teachers.filter(department_id=dept_filter)
    departments = Department.objects.all()
    return render(request, 'teachers/list.html', {
        'teachers': teachers, 'departments': departments,
        'query': query, 'dept_filter': dept_filter
    })


@login_required
def teacher_detail(request, pk):
    teacher = get_object_or_404(Teacher, pk=pk)
    return render(request, 'teachers/detail.html', {'teacher': teacher})


from django.db import transaction

@login_required
@admin_required
def teacher_add(request):
    if request.method == 'POST':
        try:
            with transaction.atomic():
                username = request.POST['employee_id'].lower()
                user = User.objects.create_user(
                    username=username,
                    email=request.POST['email'],
                    password=request.POST.get('password', 'teacher@123'),
                    first_name=request.POST['first_name'],
                    last_name=request.POST['last_name'],
                )
                UserProfile.objects.create(user=user, role='teacher')
                teacher = Teacher.objects.create(
                    user=user,
                    employee_id=request.POST['employee_id'],
                    first_name=request.POST['first_name'],
                    last_name=request.POST['last_name'],
                    email=request.POST['email'],
                    phone=request.POST['phone'],
                    gender=request.POST['gender'],
                    date_of_birth=request.POST['date_of_birth'],
                    address=request.POST['address'],
                    department_id=request.POST.get('department') or None,
                    qualification=request.POST.get('qualification', ''),
                    experience_years=request.POST.get('experience_years', 0),
                    salary=request.POST.get('salary', 0),
                    photo=request.FILES.get('photo'),
                )
                subjects = request.POST.getlist('subjects')
                if subjects:
                    teacher.subjects.set(subjects)
            messages.success(request, f'Teacher {teacher.get_full_name()} added successfully!')
            return redirect('teacher_list')
        except Exception as e:
            messages.error(request, f'Error: {str(e)}')
    departments = Department.objects.all()
    subjects = Subject.objects.filter(is_active=True)
    return render(request, 'teachers/form.html', {
        'departments': departments, 'subjects': subjects, 'action': 'Add'
    })


@login_required
@admin_required
def teacher_edit(request, pk):
    teacher = get_object_or_404(Teacher, pk=pk)
    if request.method == 'POST':
        try:
            teacher.first_name = request.POST['first_name']
            teacher.last_name = request.POST['last_name']
            teacher.email = request.POST['email']
            teacher.phone = request.POST['phone']
            teacher.gender = request.POST['gender']
            teacher.date_of_birth = request.POST['date_of_birth']
            teacher.address = request.POST['address']
            teacher.department_id = request.POST.get('department') or None
            teacher.qualification = request.POST.get('qualification', '')
            teacher.experience_years = request.POST.get('experience_years', 0)
            teacher.salary = request.POST.get('salary', 0)
            if request.FILES.get('photo'):
                teacher.photo = request.FILES['photo']
            teacher.save()
            subjects = request.POST.getlist('subjects')
            teacher.subjects.set(subjects)
            messages.success(request, 'Teacher updated successfully!')
            return redirect('teacher_detail', pk=pk)
        except Exception as e:
            messages.error(request, f'Error: {str(e)}')
    departments = Department.objects.all()
    subjects = Subject.objects.filter(is_active=True)
    return render(request, 'teachers/form.html', {
        'teacher': teacher, 'departments': departments,
        'subjects': subjects, 'action': 'Edit'
    })


@login_required
@admin_required
def teacher_delete(request, pk):
    teacher = get_object_or_404(Teacher, pk=pk)
    if request.method == 'POST':
        teacher.is_active = False
        teacher.save()
        messages.success(request, 'Teacher deactivated.')
        return redirect('teacher_list')
    return render(request, 'teachers/confirm_delete.html', {'teacher': teacher})
