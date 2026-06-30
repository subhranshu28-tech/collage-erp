from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from .models import Attendance
from students.models import Student
from courses.models import Subject, Course
from teachers.models import Teacher


@login_required
def attendance_list(request):
    date_filter = request.GET.get('date', str(timezone.now().date()))
    subject_filter = request.GET.get('subject', '')
    attendances = Attendance.objects.filter(date=date_filter).select_related('student', 'subject')
    if subject_filter:
        attendances = attendances.filter(subject_id=subject_filter)
    subjects = Subject.objects.filter(is_active=True)
    return render(request, 'attendance/list.html', {
        'attendances': attendances, 'subjects': subjects,
        'date_filter': date_filter, 'subject_filter': subject_filter
    })


@login_required
def mark_attendance(request):
    if request.method == 'POST':
        subject_id = request.POST['subject']
        date = request.POST['date']
        student_ids = request.POST.getlist('student_ids')
        present_ids = request.POST.getlist('present_ids')

        teacher = None
        try:
            teacher = Teacher.objects.get(user=request.user)
        except Teacher.DoesNotExist:
            teacher = None

        for sid in student_ids:
            status = 'present' if sid in present_ids else 'absent'
            Attendance.objects.update_or_create(
                student_id=sid, subject_id=subject_id, date=date,
                defaults={'status': status, 'teacher': teacher}
            )
        messages.success(request, 'Attendance marked successfully!')
        return redirect('attendance_list')

    courses = Course.objects.filter(is_active=True)
    subjects = Subject.objects.filter(is_active=True)
    today = timezone.now().date()

    course_id = request.GET.get('course', '')
    subject_id = request.GET.get('subject', '')
    students = []
    if subject_id:
        subject = get_object_or_404(Subject, pk=subject_id)
        students = Student.objects.filter(course=subject.course, is_active=True)

    return render(request, 'attendance/mark.html', {
        'courses': courses, 'subjects': subjects, 'students': students,
        'today': today, 'selected_subject': subject_id, 'selected_course': course_id
    })


@login_required
def attendance_report(request):
    student_id = request.GET.get('student', '')
    subject_id = request.GET.get('subject', '')
    month = request.GET.get('month', '')

    attendances = Attendance.objects.all().select_related('student', 'subject')
    if student_id:
        attendances = attendances.filter(student_id=student_id)
    if subject_id:
        attendances = attendances.filter(subject_id=subject_id)
    if month:
        try:
            year, m = month.split('-')
            attendances = attendances.filter(date__year=int(year), date__month=int(m))
        except (ValueError, AttributeError):
            pass

    total = attendances.count()
    present = attendances.filter(status='present').count()
    pct = round(present / total * 100, 1) if total else 0

    students = Student.objects.filter(is_active=True)
    subjects = Subject.objects.filter(is_active=True)

    return render(request, 'attendance/report.html', {
        'attendances': attendances, 'students': students, 'subjects': subjects,
        'total': total, 'present': present, 'pct': pct,
        'student_id': student_id, 'subject_id': subject_id, 'month': month
    })
