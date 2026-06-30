from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Notice


@login_required
def notice_list(request):
    notices = Notice.objects.filter(is_active=True).order_by('-created_at')
    priority_filter = request.GET.get('priority', '')
    if priority_filter:
        notices = notices.filter(priority=priority_filter)
    return render(request, 'notices/list.html', {'notices': notices, 'priority_filter': priority_filter})


@login_required
def notice_detail(request, pk):
    notice = get_object_or_404(Notice, pk=pk)
    return render(request, 'notices/detail.html', {'notice': notice})


@login_required
def notice_add(request):
    if request.method == 'POST':
        try:
            Notice.objects.create(
                title=request.POST['title'],
                content=request.POST['content'],
                priority=request.POST['priority'],
                target_audience=request.POST['target_audience'],
                expiry_date=request.POST.get('expiry_date') or None,
                attachment=request.FILES.get('attachment'),
                created_by=request.user,
            )
            messages.success(request, 'Notice published successfully!')
            return redirect('notice_list')
        except Exception as e:
            messages.error(request, f'Error: {str(e)}')
    return render(request, 'notices/form.html', {'action': 'Add'})


@login_required
def notice_edit(request, pk):
    notice = get_object_or_404(Notice, pk=pk)
    if request.method == 'POST':
        try:
            notice.title = request.POST['title']
            notice.content = request.POST['content']
            notice.priority = request.POST['priority']
            notice.target_audience = request.POST['target_audience']
            notice.expiry_date = request.POST.get('expiry_date') or None
            if request.FILES.get('attachment'):
                notice.attachment = request.FILES['attachment']
            notice.save()
            messages.success(request, 'Notice updated!')
            return redirect('notice_detail', pk=pk)
        except Exception as e:
            messages.error(request, f'Error: {str(e)}')
    return render(request, 'notices/form.html', {'notice': notice, 'action': 'Edit'})


@login_required
def notice_delete(request, pk):
    notice = get_object_or_404(Notice, pk=pk)
    if request.method == 'POST':
        notice.is_active = False
        notice.save()
        messages.success(request, 'Notice removed.')
        return redirect('notice_list')
    return render(request, 'notices/confirm_delete.html', {'notice': notice})
