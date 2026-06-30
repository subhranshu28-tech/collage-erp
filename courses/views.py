from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Course, Subject, Department


@login_required
def course_list(request):
    courses = Course.objects.filter(is_active=True).select_related('department').prefetch_related('subjects')
    departments = Department.objects.all()
    return render(request, 'courses/list.html', {'courses': courses, 'departments': departments})


@login_required
def course_add(request):
    if request.method == 'POST':
        try:
            Course.objects.create(
                name=request.POST['name'],
                code=request.POST['code'],
                department_id=request.POST.get('department') or None,
                duration_years=request.POST['duration_years'],
                description=request.POST.get('description', ''),
            )
            messages.success(request, 'Course added successfully!')
            return redirect('course_list')
        except Exception as e:
            messages.error(request, f'Error: {str(e)}')
    departments = Department.objects.all()
    return render(request, 'courses/form.html', {'departments': departments, 'action': 'Add Course'})


@login_required
def course_edit(request, pk):
    course = get_object_or_404(Course, pk=pk)
    if request.method == 'POST':
        try:
            course.name = request.POST['name']
            course.code = request.POST['code']
            course.department_id = request.POST.get('department') or None
            course.duration_years = request.POST['duration_years']
            course.description = request.POST.get('description', '')
            course.save()
            messages.success(request, 'Course updated!')
            return redirect('course_list')
        except Exception as e:
            messages.error(request, f'Error: {str(e)}')
    departments = Department.objects.all()
    return render(request, 'courses/form.html', {'course': course, 'departments': departments, 'action': 'Edit Course'})


@login_required
def subject_list(request):
    subjects = Subject.objects.filter(is_active=True).select_related('course')
    courses = Course.objects.filter(is_active=True)
    return render(request, 'courses/subjects.html', {'subjects': subjects, 'courses': courses})


@login_required
def subject_add(request):
    if request.method == 'POST':
        try:
            Subject.objects.create(
                name=request.POST['name'],
                code=request.POST['code'],
                course_id=request.POST['course'],
                semester=request.POST['semester'],
                credits=request.POST['credits'],
            )
            messages.success(request, 'Subject added successfully!')
            return redirect('subject_list')
        except Exception as e:
            messages.error(request, f'Error: {str(e)}')
    courses = Course.objects.filter(is_active=True)
    return render(request, 'courses/subject_form.html', {'courses': courses, 'action': 'Add Subject'})


@login_required
def department_list(request):
    departments = Department.objects.prefetch_related('courses')
    if request.method == 'POST':
        try:
            Department.objects.create(
                name=request.POST['name'],
                code=request.POST['code'],
                description=request.POST.get('description', '')
            )
            messages.success(request, 'Department added!')
            return redirect('department_list')
        except Exception as e:
            messages.error(request, f'Error: {str(e)}')
    return render(request, 'courses/departments.html', {'departments': departments})
