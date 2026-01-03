from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from .forms import LoginForm, CustomPasswordChangeForm, SignupForm
from .models import Company, User
from employees.models import Employee
from django.contrib import messages
import random
import string
import datetime

def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = LoginForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            if user.is_first_login:
                return redirect('password_change')
            return redirect('dashboard')
    else:
        form = LoginForm()
    return render(request, 'accounts/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def dashboard_view(request):
    if request.user.role == 'ADMIN':
        return render(request, 'dashboard/admin_dashboard.html')
    else:
        return render(request, 'dashboard/employee_dashboard.html')

@login_required
def password_change_view(request):
    if request.method == 'POST':
        form = CustomPasswordChangeForm(user=request.user, data=request.POST)
        if form.is_valid():
            user = form.save()
            user.is_first_login = False
            user.save()
            # Keep user logged in after password change
            from django.contrib.auth import update_session_auth_hash
            update_session_auth_hash(request, user)
            messages.success(request, 'Your password was successfully updated!')
            return redirect('dashboard')
    else:
        form = CustomPasswordChangeForm(user=request.user)
    return render(request, 'accounts/password_change.html', {'form': form})

def signup_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        form = SignupForm(request.POST, request.FILES)
        if form.is_valid():
            # 1. Create Company
            company = Company.objects.create(
                name=form.cleaned_data['company_name'],
                logo=form.cleaned_data['company_logo']
            )

            # 2. Generate Password: <Name>@<Phone>
            first_name = form.cleaned_data['first_name']
            phone = form.cleaned_data['phone_number']
            password = f"{first_name}@{phone}"

            # 3. Create User
            # Temporary username, will be updated by Employee signal
            temp_username = f"TEMP_{random.randint(10000,99999)}"
            user = User.objects.create_user(username=temp_username, email=form.cleaned_data['email'], password=password)
            user.role = 'EMPLOYEE' # As requested
            user.is_first_login = True
            user.save()

            # 4. Create Employee
            employee = Employee.objects.create(
                user=user,
                company=company,
                first_name=first_name,
                last_name=form.cleaned_data['last_name'],
                phone_number=phone,
                date_of_joining=datetime.date.today(),
                designation='Admin', # Default designation for the first user of a company? Or just 'Employee'? User said "make them employee".
                department='Management'
            )
            
            # Refresh to get the updated username from signal
            user.refresh_from_db()

            messages.success(request, f"Account created! Login ID: {user.username} | Password: {password}")
            return redirect('login')
    else:
        form = SignupForm()
    return render(request, 'accounts/signup.html', {'form': form})
