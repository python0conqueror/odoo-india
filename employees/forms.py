from django import forms
from .models import Employee
from accounts.models import User
import string
import random

class EmployeeCreationForm(forms.ModelForm):
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={'class': 'form-control'}))
    
    class Meta:
        model = Employee
        fields = ['first_name', 'last_name', 'date_of_joining', 'designation', 'department', 'phone_number', 'address', 'photo']
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'date_of_joining': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'designation': forms.TextInput(attrs={'class': 'form-control'}),
            'department': forms.TextInput(attrs={'class': 'form-control'}),
            'phone_number': forms.TextInput(attrs={'class': 'form-control'}),
            'address': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'photo': forms.FileInput(attrs={'class': 'form-control'}),
        }

    def save(self, commit=True):
        # Create User first
        first_name = self.cleaned_data['first_name']
        last_name = self.cleaned_data['last_name']
        year = self.cleaned_data['date_of_joining'].year
        
        # Temporary username, will be updated in model save
        temp_username = f"TEMP_{random.randint(1000,9999)}" 
        
        # Generate random password
        chars = string.ascii_letters + string.digits + "!@#$%"
        password = ''.join(random.choice(chars) for i in range(10))
        
        user = User.objects.create_user(username=temp_username, email=self.cleaned_data['email'], password=password)
        user.role = 'EMPLOYEE'
        user.is_first_login = True
        user.save()
        
        employee = super().save(commit=False)
        employee.user = user
        if commit:
            employee.save()
        
        # Send email (mock)
        print(f"========================================")
        print(f"CREDENTIALS FOR {first_name} {last_name}")
        print(f"Username: {user.username}") # Will be updated by signal/save logic
        print(f"Password: {password}")
        print(f"========================================")
        
        return employee

class EmployeeEditForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = ['first_name', 'last_name', 'designation', 'department', 'phone_number', 'address', 'photo']
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'designation': forms.TextInput(attrs={'class': 'form-control'}),
            'department': forms.TextInput(attrs={'class': 'form-control'}),
            'phone_number': forms.TextInput(attrs={'class': 'form-control'}),
            'address': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'photo': forms.FileInput(attrs={'class': 'form-control'}),
        }
