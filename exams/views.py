from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Exam, ExamResult
from students.models import Student
from courses.models import Course, Subject


@login_required
def exam_list(request):
    exams = Exam.objects.select_related('course').order_by('-date')
    return render(request, 'exams/list.html', {'exams': exams})


@login_required
def exam_add(request):
    if request.method == 'POST':
        try:
            Exam.objects.create(
                name=request.POST['name'],
                exam_type=request.POST['exam_type'],
                course_id=request.POST['course'],
                semester=request.POST['semester'],
                date=request.POST['date'],
                total_marks=request.POST['total_marks'],
                passing_marks=request.POST['passing_marks'],
            )
            messages.success(request, 'Exam created successfully!')
            return redirect('exam_list')
        except Exception as e:
            messages.error(request, f'Error: {str(e)}')
    courses = Course.objects.filter(is_active=True)
    return render(request, 'exams/form.html', {'courses': courses, 'action': 'Add Exam'})


@login_required
def exam_detail(request, pk):
    exam = get_object_or_404(Exam, pk=pk)
    results = ExamResult.objects.filter(exam=exam).select_related('student', 'subject')
    return render(request, 'exams/detail.html', {'exam': exam, 'results': results})


@login_required
def enter_marks(request, pk):
    exam = get_object_or_404(Exam, pk=pk)
    if request.method == 'POST':
        try:
            subject_id = request.POST['subject']
            student_ids = request.POST.getlist('student_ids')
            for sid in student_ids:
                marks_key = f'marks_{sid}'
                marks_str = request.POST.get(marks_key, '').strip()
                if marks_str:
                    try:
                        marks = float(marks_str)
                    except ValueError:
                        continue
                    ExamResult.objects.update_or_create(
                        exam=exam, student_id=sid, subject_id=subject_id,
                        defaults={
                            'marks_obtained': marks,
                            'remarks': request.POST.get(f'remarks_{sid}', '')
                        }
                    )
            messages.success(request, 'Marks saved successfully!')
            return redirect('exam_detail', pk=pk)
        except Exception as e:
            messages.error(request, f'Error saving marks: {str(e)}')

    subjects = Subject.objects.filter(course=exam.course, semester=exam.semester)
    selected_subject_id = request.GET.get('subject', '')
    students = []
    existing_results = {}
    if selected_subject_id:
        students = Student.objects.filter(course=exam.course, semester=exam.semester, is_active=True)
        existing_results = {r.student_id: r for r in ExamResult.objects.filter(exam=exam, subject_id=selected_subject_id)}

    return render(request, 'exams/enter_marks.html', {
        'exam': exam, 'subjects': subjects, 'students': students,
        'existing_results': existing_results, 'selected_subject': selected_subject_id
    })
