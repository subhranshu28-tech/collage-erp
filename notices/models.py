from django.db import models
from django.contrib.auth.models import User


class Notice(models.Model):
    PRIORITY = [('low', 'Low'), ('medium', 'Medium'), ('high', 'High'), ('urgent', 'Urgent')]
    TARGET = [('all', 'All'), ('students', 'Students Only'), ('teachers', 'Teachers Only'), ('admin', 'Admin Only')]

    title = models.CharField(max_length=200)
    content = models.TextField()
    priority = models.CharField(max_length=10, choices=PRIORITY, default='medium')
    target_audience = models.CharField(max_length=20, choices=TARGET, default='all')
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)
    attachment = models.FileField(upload_to='notices/', blank=True, null=True)
    expiry_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-created_at']
