from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Payroll

@login_required
def payroll_list(request):
    if request.user.role == 'ADMIN':
        payrolls = Payroll.objects.all().order_by('-year', '-generated_on')
    else:
        payrolls = Payroll.objects.filter(employee=request.user.employee_profile).order_by('-year', '-generated_on')
    return render(request, 'payroll/payroll_list.html', {'payrolls': payrolls})

@login_required
def payroll_detail(request, pk):
    payroll = get_object_or_404(Payroll, pk=pk)
    if request.user.role != 'ADMIN' and request.user.employee_profile != payroll.employee:
        return redirect('dashboard')
    return render(request, 'payroll/salary_slip.html', {'payroll': payroll})
