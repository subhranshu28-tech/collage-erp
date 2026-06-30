from django.contrib import admin
from .models import TimeSlot
@admin.register(TimeSlot)
class TimeSlotAdmin(admin.ModelAdmin):
    list_display = ['course', 'semester', 'day', 'start_time', 'end_time', 'subject', 'teacher', 'room']
    list_filter = ['day', 'course', 'semester']
