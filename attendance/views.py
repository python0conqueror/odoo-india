from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from .models import Attendance
from employees.models import Employee
from django.contrib import messages

@login_required
def check_in(request):
    employee = request.user.employee_profile
    today = timezone.now().date()
    
    attendance, created = Attendance.objects.get_or_create(employee=employee, date=today)
    
    if not attendance.check_in:
        attendance.check_in = timezone.now().time()
        attendance.status = 'PRESENT'
        attendance.save()
        messages.success(request, 'Checked in successfully!')
    else:
        messages.warning(request, 'You have already checked in today.')
    
    return redirect('dashboard')

@login_required
def check_out(request):
    employee = request.user.employee_profile
    today = timezone.now().date()
    
    try:
        attendance = Attendance.objects.get(employee=employee, date=today)
        if not attendance.check_out:
            attendance.check_out = timezone.now().time()
            attendance.save()
            messages.success(request, 'Checked out successfully!')
        else:
            messages.warning(request, 'You have already checked out today.')
    except Attendance.DoesNotExist:
        messages.error(request, 'You need to check in first.')
    
    return redirect('dashboard')

@login_required
def attendance_list(request):
    if request.user.role == 'ADMIN':
        attendance_records = Attendance.objects.all().order_by('-date')
    else:
        attendance_records = Attendance.objects.filter(employee=request.user.employee_profile).order_by('-date')
    
    return render(request, 'attendance/attendance_list.html', {'attendance_records': attendance_records})
