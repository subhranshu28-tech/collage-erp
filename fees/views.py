from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from .models import FeePayment, FeeStructure
from students.models import Student


from django.db.models import Sum

@login_required
def fee_list(request):
    status_filter = request.GET.get('status', '')
    payments = FeePayment.objects.select_related('student', 'fee_structure')
    if status_filter:
        payments = payments.filter(status=status_filter)
    agg = payments.aggregate(due=Sum('amount_due'), paid=Sum('amount_paid'))
    total_due = agg['due'] or 0
    total_collected = agg['paid'] or 0
    return render(request, 'fees/list.html', {
        'payments': payments, 'status_filter': status_filter,
        'total_due': total_due, 'total_collected': total_collected
    })


@login_required
def fee_add(request):
    if request.method == 'POST':
        try:
            student_id = request.POST['student']
            fee_structure_id = request.POST['fee_structure']
            fs = get_object_or_404(FeeStructure, pk=fee_structure_id)
            FeePayment.objects.create(
                student_id=student_id,
                fee_structure=fs,
                amount_due=fs.amount,
                due_date=request.POST['due_date'],
                remarks=request.POST.get('remarks', ''),
            )
            messages.success(request, 'Fee record created!')
            return redirect('fee_list')
        except Exception as e:
            messages.error(request, f'Error: {str(e)}')
    students = Student.objects.filter(is_active=True)
    fee_structures = FeeStructure.objects.filter(is_active=True)
    return render(request, 'fees/form.html', {'students': students, 'fee_structures': fee_structures})


@login_required
def collect_payment(request, pk):
    payment = get_object_or_404(FeePayment, pk=pk)
    if request.method == 'POST':
        try:
            amount = float(request.POST['amount_paid'])
            payment.amount_paid += amount
            payment.payment_method = request.POST.get('payment_method', 'cash')
            payment.transaction_id = request.POST.get('transaction_id', '')
            payment.paid_date = timezone.now().date()
            if payment.amount_paid >= payment.amount_due:
                payment.status = 'paid'
            elif payment.amount_paid > 0:
                payment.status = 'partial'
            payment.save()
            messages.success(request, f'Payment of ₹{amount} collected successfully!')
            return redirect('fee_list')
        except Exception as e:
            messages.error(request, f'Error: {str(e)}')
    return render(request, 'fees/collect.html', {'payment': payment})


@login_required
def fee_structure_list(request):
    structures = FeeStructure.objects.filter(is_active=True)
    if request.method == 'POST':
        try:
            FeeStructure.objects.create(
                name=request.POST['name'],
                fee_type=request.POST['fee_type'],
                amount=request.POST['amount'],
                academic_year=request.POST['academic_year'],
                semester=request.POST.get('semester', 0),
            )
            messages.success(request, 'Fee structure added!')
            return redirect('fee_structure_list')
        except Exception as e:
            messages.error(request, f'Error: {str(e)}')
    return render(request, 'fees/structures.html', {'structures': structures})


@login_required
def student_fees(request, student_id):
    student = get_object_or_404(Student, pk=student_id)
    payments = FeePayment.objects.filter(student=student).select_related('fee_structure')
    agg = payments.aggregate(due=Sum('amount_due'), paid=Sum('amount_paid'))
    total_due = agg['due'] or 0
    total_paid = agg['paid'] or 0
    return render(request, 'fees/student_fees.html', {
        'student': student, 'payments': payments,
        'total_due': total_due, 'total_paid': total_paid,
        'balance': total_due - total_paid
    })
