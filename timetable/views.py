from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import TimeSlot
from courses.models import Course, Subject
from teachers.models import Teacher


@login_required
def timetable_view(request):
    course_id = request.GET.get('course', '')
    semester = request.GET.get('semester', '1')
    slots = TimeSlot.objects.select_related('subject', 'teacher')
    if course_id:
        slots = slots.filter(course_id=course_id, semester=semester)
    courses = Course.objects.filter(is_active=True)
    days_dict = dict(TimeSlot.DAYS)
    timetable = {}
    for slot in slots:
        day_name = days_dict.get(slot.day, str(slot.day))
        if day_name not in timetable:
            timetable[day_name] = []
        timetable[day_name].append(slot)
    return render(request, 'timetable/view.html', {
        'timetable': timetable, 'courses': courses,
        'selected_course': course_id, 'selected_semester': semester,
        'days': days_dict,
    })


@login_required
def timetable_add(request):
    if request.method == 'POST':
        try:
            TimeSlot.objects.create(
                day=request.POST['day'],
                start_time=request.POST['start_time'],
                end_time=request.POST['end_time'],
                course_id=request.POST['course'],
                semester=request.POST['semester'],
                subject_id=request.POST['subject'],
                teacher_id=request.POST.get('teacher') or None,
                room=request.POST.get('room', ''),
            )
            messages.success(request, 'Timetable entry added!')
        except Exception as e:
            messages.error(request, f'Error: {str(e)}')
        return redirect('timetable_view')
    courses = Course.objects.filter(is_active=True)
    subjects = Subject.objects.filter(is_active=True)
    teachers = Teacher.objects.filter(is_active=True)
    days = TimeSlot.DAYS
    return render(request, 'timetable/form.html', {
        'courses': courses, 'subjects': subjects,
        'teachers': teachers, 'days': days
    })


@login_required
def timetable_delete(request, pk):
    slot = get_object_or_404(TimeSlot, pk=pk)
    if request.method == 'POST':
        slot.delete()
        messages.success(request, 'Entry removed.')
    return redirect('timetable_view')
