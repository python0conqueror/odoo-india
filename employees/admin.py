from django.contrib import admin
from .models import Employee

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('user', 'first_name', 'last_name', 'designation', 'department', 'date_of_joining')
    search_fields = ('first_name', 'last_name', 'user__username')
