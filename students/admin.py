from django.contrib import admin
from .models import Student
@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['roll_number', 'first_name', 'last_name', 'course', 'year', 'semester', 'is_active']
    list_filter = ['course', 'year', 'semester', 'is_active', 'gender']
    search_fields = ['roll_number', 'first_name', 'last_name', 'email']
    list_per_page = 25
