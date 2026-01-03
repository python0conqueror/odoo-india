from django.db import models
from django.conf import settings
from accounts.models import Company
from django.db.models.signals import post_save
from django.dispatch import receiver
import datetime

class Employee(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='employee_profile')
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='employees', null=True, blank=True)
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    date_of_joining = models.DateField()
    designation = models.CharField(max_length=100)
    department = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=15)
    address = models.TextField()
    photo = models.ImageField(upload_to='employee_photos/', blank=True, null=True)
    serial_number = models.CharField(max_length=3, editable=False)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    def save(self, *args, **kwargs):
        if not self.serial_number:
            # Generate Serial Number
            year = self.date_of_joining.year
            count = Employee.objects.filter(date_of_joining__year=year).count() + 1
            self.serial_number = f"{count:03d}"
        
        super().save(*args, **kwargs)

        # Update User username if not set correctly (though User is created first usually)
        # Logic for ID generation: OI + FirstLetter(FN) + FirstLetter(LN) + YYYY + 000
        expected_username = f"OI{self.first_name[0].upper()}{self.last_name[0].upper()}{self.date_of_joining.year}{self.serial_number}"
        if self.user.username != expected_username:
            self.user.username = expected_username
            self.user.save()
