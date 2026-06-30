from django.contrib import admin
from .models import Notice
@admin.register(Notice)
class NoticeAdmin(admin.ModelAdmin):
    list_display = ['title', 'priority', 'target_audience', 'created_by', 'created_at', 'is_active']
    list_filter = ['priority', 'target_audience', 'is_active']
