from django.db import models
from courses.models import Course, Subject
from teachers.models import Teacher


class TimeSlot(models.Model):
    DAYS = [
        (1, 'Monday'), (2, 'Tuesday'), (3, 'Wednesday'),
        (4, 'Thursday'), (5, 'Friday'), (6, 'Saturday'),
    ]
    day = models.IntegerField(choices=DAYS)
    start_time = models.TimeField()
    end_time = models.TimeField()
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='timetable')
    semester = models.IntegerField(default=1)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    teacher = models.ForeignKey(Teacher, on_delete=models.SET_NULL, null=True, blank=True)
    room = models.CharField(max_length=50, blank=True)

    def __str__(self):
        return f"{self.get_day_display()} {self.start_time} - {self.subject.name}"

    class Meta:
        ordering = ['day', 'start_time']
        unique_together = ['day', 'start_time', 'course', 'semester']
