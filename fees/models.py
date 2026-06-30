from django.db import models
from students.models import Student


class FeeStructure(models.Model):
    FEE_TYPES = [
        ('tuition', 'Tuition Fee'),
        ('exam', 'Exam Fee'),
        ('library', 'Library Fee'),
        ('sports', 'Sports Fee'),
        ('hostel', 'Hostel Fee'),
        ('transport', 'Transport Fee'),
        ('other', 'Other'),
    ]
    name = models.CharField(max_length=100)
    fee_type = models.CharField(max_length=20, choices=FEE_TYPES)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    academic_year = models.CharField(max_length=9)  # e.g. 2024-2025
    semester = models.IntegerField(default=0)  # 0 = all semesters
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.name} - ₹{self.amount}"


class FeePayment(models.Model):
    STATUS_CHOICES = [('pending', 'Pending'), ('paid', 'Paid'), ('partial', 'Partial'), ('waived', 'Waived')]
    PAYMENT_METHODS = [('cash', 'Cash'), ('online', 'Online'), ('cheque', 'Cheque'), ('dd', 'Demand Draft')]

    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='fee_payments')
    fee_structure = models.ForeignKey(FeeStructure, on_delete=models.SET_NULL, null=True)
    amount_due = models.DecimalField(max_digits=10, decimal_places=2)
    amount_paid = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    payment_method = models.CharField(max_length=20, choices=PAYMENT_METHODS, blank=True)
    transaction_id = models.CharField(max_length=50, blank=True)
    due_date = models.DateField()
    paid_date = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')
    remarks = models.CharField(max_length=200, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def balance(self):
        return self.amount_due - self.amount_paid

    def __str__(self):
        return f"{self.student.roll_number} - {self.fee_structure} - {self.status}"

    class Meta:
        ordering = ['-due_date']
