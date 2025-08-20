from django.db import models
import random
import string

# Create your models here.
class Department(models.Model):
    name = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.name
    
    class Meta:
        ordering = ['name']
        verbose_name_plural = 'Departments'
        db_table = 'department'

class Employee(models.Model):
    last_name = models.CharField(max_length=50)
    first_name = models.CharField(max_length=50)
    middle_name = models.CharField(max_length=50, null=True, blank=True)
    employee_id = models.CharField(max_length=20, unique=True)
    date_of_employment = models.DateField()
    company = models.CharField(max_length=50)
    schedule_time = models.TimeField()
    date_hired = models.DateField()
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name='employees')
    position = models.CharField(max_length=50)
    manager_name = models.CharField(max_length=100)
    employee_email = models.EmailField(unique=True)
    
    def __str__(self):
        return f"{self.first_name} {self.last_name} - {self.employee_id}"
    
    def generate_username(self):
        """Generate username: Surname + First Letter of First Name + First Letter of Middle Name (if exists), no spaces"""
        username = (self.last_name or '').replace(' ', '')
        
        if self.first_name:
            username += self.first_name[0].replace(' ', '')
        
        if self.middle_name:
            username += self.middle_name[0].replace(' ', '')

        # Remove any spaces from the final username
        username = username.replace(' ', '')

        # Check if username already exists and add number if needed
        base_username = username
        counter = 1
        while User.objects.filter(username=username).exists():
            username = f"{base_username}{counter}"
            counter += 1
        
        return username
    
    def generate_password(self):
        """Generate random 10-character alphanumeric password"""
        characters = string.ascii_letters + string.digits
        return ''.join(random.choice(characters) for _ in range(10))
    
    def get_formatted_date_of_employment(self):
        return self.date_of_employment.strftime('%m-%d-%Y') if self.date_of_employment else ''
    
    def get_formatted_date_hired(self):
        return self.date_hired.strftime('%m-%d-%Y') if self.date_hired else ''
    
    class Meta:
        ordering = ['last_name', 'first_name']
        verbose_name_plural = 'Employees'
        db_table = 'employee'

class User(models.Model):
    employee = models.OneToOneField(Employee, on_delete=models.CASCADE, related_name='user_account')
    username = models.CharField(max_length=50, unique=True)
    password = models.CharField(max_length=255)

    def __str__(self):
        return f"{self.username} - {self.employee.first_name} {self.employee.last_name}"
    
    class Meta:
        ordering = ['username']
        verbose_name_plural = 'Users'
        db_table = 'user'
