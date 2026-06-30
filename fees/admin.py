from django.contrib import admin
from .models import FeeStructure, FeePayment
@admin.register(FeeStructure)
class FeeStructureAdmin(admin.ModelAdmin):
    list_display = ['name', 'fee_type', 'amount', 'academic_year']
@admin.register(FeePayment)
class FeePaymentAdmin(admin.ModelAdmin):
    list_display = ['student', 'fee_structure', 'amount_due', 'amount_paid', 'status', 'due_date']
    list_filter = ['status']
