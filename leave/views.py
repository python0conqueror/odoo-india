from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import LeaveRequest
from .forms import LeaveRequestForm
from django.contrib import messages

@login_required
def leave_apply(request):
    if request.method == 'POST':
        form = LeaveRequestForm(request.POST)
        if form.is_valid():
            leave = form.save(commit=False)
            leave.employee = request.user.employee_profile
            leave.save()
            messages.success(request, 'Leave application submitted successfully!')
            return redirect('leave_list')
    else:
        form = LeaveRequestForm()
    return render(request, 'leave/leave_form.html', {'form': form, 'title': 'Apply for Leave'})

@login_required
def leave_list(request):
    if request.user.role == 'ADMIN':
        leaves = LeaveRequest.objects.all().order_by('-applied_on')
    else:
        leaves = LeaveRequest.objects.filter(employee=request.user.employee_profile).order_by('-applied_on')
    return render(request, 'leave/leave_list.html', {'leaves': leaves})

@login_required
def leave_action(request, pk, action):
    if request.user.role != 'ADMIN':
        return redirect('dashboard')
    
    leave = get_object_or_404(LeaveRequest, pk=pk)
    if action == 'approve':
        leave.status = 'APPROVED'
    elif action == 'reject':
        leave.status = 'REJECTED'
    
    leave.save()
    messages.success(request, f'Leave request {action}d.')
    return redirect('leave_list')
