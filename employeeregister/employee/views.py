from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib import messages
from django.contrib.auth import logout
from .models import Employee, User, Department
from .utils import send_credentials_email
from .encryption_utils import encrypt_password, decrypt_password
from datetime import datetime, time
from functools import wraps

#USER_AUTHENTICATION

def login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        if not username or not password:
            messages.error(request, 'Please enter both username and password.')
            return render(request, 'user_authentication/login.html')
        
        try:
            # Check if username exists
            user_obj = User.objects.get(username=username)
            employee = user_obj.employee
            
            # Decrypt the stored password and check if it matches
            decrypted_password = decrypt_password(user_obj.password)
            if decrypted_password and password == decrypted_password:
                # Login successful - set session data
                request.session['user_id'] = employee.id
                request.session['username'] = username
                request.session['first_name'] = employee.first_name
                request.session['last_name'] = employee.last_name
                request.session['is_authenticated'] = True
                
                messages.success(request, f'Welcome back, {employee.first_name} {employee.last_name}!')
                return redirect('home')
            else:
                messages.error(request, 'Invalid username or password.')
                
        except User.DoesNotExist:
            messages.error(request, 'Invalid username or password.')
        except Exception as e:
            messages.error(request, f'Login error: {str(e)}')
    
    return render(request, 'user_authentication/login.html')

def logout_view(request):
    # Clear session data
    request.session.flush()
    messages.success(request, 'You have been successfully logged out.')
    return redirect('home')


def login_required_session(view_func):
    """Decorator to require session-based authentication."""
    @wraps(view_func)
    def _wrapped(request, *args, **kwargs):
        if not request.session.get('is_authenticated'):
            messages.info(request, 'Please log in to continue.')
            return redirect('login')
        return view_func(request, *args, **kwargs)
    return _wrapped

def register(request):
    departments = Department.objects.all().order_by('name')
    
    def parse_date(date_str):
        if not date_str:
            return None
        for fmt in ('%m-%d-%Y', '%Y-%m-%d'):
            try:
                return datetime.strptime(date_str, fmt).date()
            except ValueError:
                continue
        return None

    def parse_time(time_str):
        if not time_str:
            return None
        for fmt in ('%H:%M', '%H:%M:%S'):
            try:
                return datetime.strptime(time_str, fmt).time()
            except ValueError:
                continue
        return None
        
    if not request.method == 'POST':
        return render(request, 'user_authentication/register.html', {'departments': departments})
        
    try:
        # Get or create department
        department_name = request.POST.get('department')
        
        required_fields = [
            'last_name', 'first_name', 'employee_id', 'employee_email',
            'department', 'position', 'manager_name',
            'date_of_employment', 'date_hired', 'schedule_time'
        ]
        
        missing_fields = [field for field in required_fields if not request.POST.get(field)]
        
        if missing_fields:
            messages.error(request, 'Please fill in all required fields')
            return render(request, 'user_authentication/register.html', {'departments': departments})
        
        # If all required fields are present
        department, created = Department.objects.get_or_create(name=department_name)
        
        employee = Employee(
            last_name=request.POST.get('last_name'),
            first_name=request.POST.get('first_name'),
            middle_name=request.POST.get('middle_name') or None,
            employee_id=request.POST.get('employee_id'),
            employee_email=request.POST.get('employee_email'),
            company=request.POST.get('company'),
            department=department,
            position=request.POST.get('position'),
            manager_name=request.POST.get('manager_name'),
            date_of_employment=parse_date(request.POST.get('date_of_employment')),
            date_hired=parse_date(request.POST.get('date_hired')),
            schedule_time=parse_time(request.POST.get('schedule_time'))
        )
        
        try:
            employee.save()
            
            # Generate and save username and password in User model
            generated_username = employee.generate_username()
            generated_password = employee.generate_password()
            encrypted_password = encrypt_password(generated_password)
            
            User.objects.create(
                employee=employee,
                username=generated_username,
                password=encrypted_password
            )
            
            # Store plain credentials in session
            request.session['temp_password'] = generated_password
            request.session['temp_username'] = generated_username
            
            # Send credentials email
            email_sent = send_credentials_email(employee, generated_username, generated_password, request)
            
            # Success messages
            messages.success(request, f'Employee {employee.first_name} {employee.last_name} registered successfully!')
            if email_sent:
                messages.success(request, f'Login credentials have been sent to {employee.employee_email}')
            else:
                messages.warning(request, f'Failed to send credentials email to {employee.employee_email}')
            
            return redirect('home')
            
        except Exception:
            # If there's an error saving to database, delete the employee if it was created
            if employee.pk:
                employee.delete()
            messages.error(request, 'Registration failed. Please try again.')
            
    except Exception:
        messages.error(request, 'Registration failed. Please try again.')
    
    return render(request, 'user_authentication/register.html', {'departments': departments})

#----------------------------------------------------------------------------------------------------------------------------

#USER_INTERFACE

@login_required_session
def home(request):
    context = {}
    try:
        user_id = request.session.get('user_id')
        employee = Employee.objects.get(id=user_id)
        
        # Get user account
        user_obj = User.objects.get(employee=employee)
        
        # Get username and password from session if coming from registration
        temp_password = request.session.get('temp_password')
        temp_username = request.session.get('temp_username')
        
        # Always show the username
        context['username'] = temp_username or user_obj.username
        
        # Show the original password if it exists in session
        if temp_password:
            context['password'] = temp_password
        else:
            context['password'] = '********'
        
        context['employee'] = employee
        context['is_authenticated'] = True
        
    except Employee.DoesNotExist:
        request.session.flush()
        messages.error(request, 'User session expired. Please login again.')
        return redirect('login')
        
    return render(request, 'user_interface/home.html', context)