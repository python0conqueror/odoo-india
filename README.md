# Dayflow - Human Resource Management System

Dayflow is a complete HRMS built with Django, featuring Employee Management, Attendance, Leave Management, and Payroll.

## Features
- **Role-Based Access Control:** Admin/HR and Employee roles.
- **Employee Management:** Profile creation, auto-generated Login IDs.
- **Attendance:** Check-in/Check-out, daily status tracking.
- **Leave Management:** Apply for leave, approval workflow.
- **Payroll:** Salary slip generation and management.
- **Security:** Forced password reset on first login.

## Prerequisites
- Python 3.8+
- pip

## Installation

1. **Clone the repository** (if applicable) or navigate to the project directory:
   ```bash
   cd dayflow
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # Linux/Mac
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Apply migrations:**
   ```bash
   python manage.py makemigrations accounts employees attendance leave payroll
   python manage.py migrate
   ```

5. **Create a Superuser (Admin):**
   ```bash
   python manage.py createsuperuser
   ```
   Follow the prompts to create the admin account. Note: This admin account will have the 'Admin / HR' role by default if you log in via the Django Admin panel, but for the main dashboard, ensure you set the role correctly if creating via code, or just use the admin panel to update the role to 'ADMIN'.

   *Tip: The custom user model defaults to 'EMPLOYEE'. You may need to update your superuser's role to 'ADMIN' in the Django Admin interface (`/admin/`) after logging in.*

6. **Run the server:**
   ```bash
   python manage.py runserver
   ```

7. **Access the application:**
   - Open `http://127.0.0.1:8000/` in your browser.
   - Login with your credentials.

## Usage Guide

### Admin / HR
1. Log in to the dashboard.
2. Go to **Employees** -> **Add Employee** to onboard new staff.
   - The system will auto-generate the Login ID (e.g., `OIRS2024001`) and a temporary password.
   - Share these credentials with the employee.
3. Manage **Attendance**, **Leave Requests**, and **Payroll** from the dashboard.

### Employee
1. Log in using the provided credentials.
2. You will be forced to change your password on the first login.
3. Use the dashboard to **Check In/Out**, **Apply for Leave**, and **View Payslips**.

## Project Structure
- `accounts/`: Authentication and User model.
- `employees/`: Employee profiles and ID generation.
- `attendance/`: Daily attendance tracking.
- `leave/`: Leave application and approval.
- `payroll/`: Salary management.
- `templates/`: HTML templates using Bootstrap 5.
