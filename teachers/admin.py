from django.contrib import admin
from .models import Teacher
@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ['employee_id', 'first_name', 'last_name', 'department', 'qualification', 'is_active']
    list_filter = ['department', 'is_active', 'gender']
    search_fields = ['employee_id', 'first_name', 'last_name', 'email']
