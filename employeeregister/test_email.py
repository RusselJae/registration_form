#!/usr/bin/env python
"""
Test script for email functionality
Run this script to test if email configuration is working correctly
"""

import os
import sys
import django

# Add the project directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Set Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'employeeregister.settings')
django.setup()

from employee.models import Employee
from employee.utils import send_credentials_email

def test_email_functionality():
    """Test the email functionality with a sample employee"""
    
    print("Testing Email Functionality...")
    print("=" * 50)
    
    try:
        # Check if we have any employees in the database
        employees = Employee.objects.all()
        
        if not employees.exists():
            print("No employees found in database.")
            print("Please register an employee first or create one via Django admin.")
            return False
        
        # Get the first employee for testing
        test_employee = employees.first()
        print(f"Testing with employee: {test_employee.first_name} {test_employee.last_name}")
        print(f"Email: {test_employee.employee_email}")
        
        # Test email sending
        print("\nSending test email...")
        success = send_credentials_email(
            employee=test_employee,
            username="testuser123",
            password="testpass123"
        )
        
        if success:
            print("✅ Email sent successfully!")
            print(f"Check {test_employee.employee_email} for the test email.")
        else:
            print("❌ Failed to send email. Check the logs for details.")
            return False
            
    except Exception as e:
        print(f"❌ Error during email test: {str(e)}")
        return False
    
    return True

def check_email_config():
    """Check if email configuration is properly set up"""
    
    print("Checking Email Configuration...")
    print("=" * 50)
    
    try:
        from django.conf import settings
        
        print(f"EMAIL_BACKEND: {settings.EMAIL_BACKEND}")
        print(f"EMAIL_HOST: {settings.EMAIL_HOST}")
        print(f"EMAIL_PORT: {settings.EMAIL_PORT}")
        print(f"EMAIL_USE_TLS: {settings.EMAIL_USE_TLS}")
        print(f"EMAIL_HOST_USER: {settings.EMAIL_HOST_USER}")
        print(f"EMAIL_HOST_PASSWORD: {'*' * len(settings.EMAIL_HOST_PASSWORD) if settings.EMAIL_HOST_PASSWORD else 'Not set'}")
        print(f"DEFAULT_FROM_EMAIL: {settings.DEFAULT_FROM_EMAIL}")
        
        # Check if configuration looks valid
        if (settings.EMAIL_HOST_USER and 
            settings.EMAIL_HOST_USER != 'your-email@gmail.com' and
            settings.EMAIL_HOST_PASSWORD and
            settings.EMAIL_HOST_PASSWORD != 'your-app-password'):
            print("\n✅ Email configuration appears to be set up correctly!")
            return True
        else:
            print("\n❌ Email configuration needs to be updated!")
            print("Please update the email_config.py file with your Gmail credentials.")
            return False
            
    except Exception as e:
        print(f"❌ Error checking configuration: {str(e)}")
        return False

if __name__ == "__main__":
    print("Employee Registry - Email Test Script")
    print("=" * 50)
    
    # Check configuration first
    config_ok = check_email_config()
    
    if config_ok:
        print("\n" + "=" * 50)
        # Test email functionality
        email_ok = test_email_functionality()
        
        if email_ok:
            print("\n🎉 All tests passed! Email functionality is working correctly.")
        else:
            print("\n❌ Email test failed. Check the configuration and try again.")
    else:
        print("\n❌ Configuration check failed. Please fix the email configuration first.")
        print("\nSetup Instructions:")
        print("1. Update email_config.py with your Gmail credentials")
        print("2. Make sure 2FA is enabled on your Gmail account")
        print("3. Generate an App Password for this application")
        print("4. Run this test script again")





