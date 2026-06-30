from django.db import models
from students.models import Student
from courses.models import Subject, Course


class Exam(models.Model):
    EXAM_TYPES = [
        ('midterm', 'Mid Term'),
        ('final', 'Final Exam'),
        ('unit', 'Unit Test'),
        ('practical', 'Practical'),
        ('assignment', 'Assignment'),
    ]

    name = models.CharField(max_length=100)
    exam_type = models.CharField(max_length=20, choices=EXAM_TYPES, default='midterm')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='exams')
    semester = models.IntegerField(default=1)
    date = models.DateField()
    total_marks = models.IntegerField(default=100)
    passing_marks = models.IntegerField(default=40)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.course.code} Sem {self.semester}"

    class Meta:
        ordering = ['-date']


class ExamResult(models.Model):
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE, related_name='results')
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='results')
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='results')
    marks_obtained = models.DecimalField(max_digits=5, decimal_places=2)
    grade = models.CharField(max_length=5, blank=True)
    remarks = models.CharField(max_length=200, blank=True)

    class Meta:
        unique_together = ['exam', 'student', 'subject']

    @property
    def is_passed(self):
        return self.marks_obtained >= self.exam.passing_marks

    @property
    def percentage(self):
        return round(self.marks_obtained / self.exam.total_marks * 100, 1)

    def save(self, *args, **kwargs):
        pct = self.percentage
        if pct >= 90: self.grade = 'A+'
        elif pct >= 80: self.grade = 'A'
        elif pct >= 70: self.grade = 'B+'
        elif pct >= 60: self.grade = 'B'
        elif pct >= 50: self.grade = 'C'
        elif pct >= 40: self.grade = 'D'
        else: self.grade = 'F'
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.student.roll_number} - {self.exam.name} - {self.marks_obtained}"
