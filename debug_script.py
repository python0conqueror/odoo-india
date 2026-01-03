import os
import django
import sys

# Add project root to path
sys.path.append(os.getcwd())

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.contrib.auth import get_user_model
from employees.models import Employee
from datetime import date

User = get_user_model()

try:
    if User.objects.filter(username='testuser2').exists():
        print("User testuser2 already exists, deleting...")
        User.objects.get(username='testuser2').delete()

    u = User.objects.create_user('testuser2', 'test@example.com', 'password')
    print("User created")
    
    e = Employee.objects.create(
        user=u,
        first_name='Test',
        last_name='User',
        date_of_joining=date.today(),
        designation='Dev',
        department='IT',
        phone_number='123',
        address='Addr'
    )
    print(f"Employee created: {e}")
    # Refresh user from db to see if username changed
    u.refresh_from_db()
    print(f"User username updated to: {u.username}")

    from leave.models import LeaveRequest
    l = LeaveRequest.objects.create(
        employee=e,
        start_date=date.today(),
        end_date=date.today(),
        leave_type='PAID',
        reason='Test Leave',
        status='PENDING'
    )
    print(f"LeaveRequest created: {l}")

except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
