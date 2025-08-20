from django.core.mail import send_mail
from django.template.loader import render_to_string
from django.conf import settings
from django.urls import reverse
import logging
from datetime import datetime, date

logger = logging.getLogger(__name__)

def _format_date_for_email(value):
    """Return a human-friendly date string regardless of input type."""
    if not value:
        return 'N/A'
    if isinstance(value, (datetime, date)):
        return value.strftime('%B %d, %Y')
    if isinstance(value, str):
        # Try common formats
        for fmt in ('%Y-%m-%d', '%m-%d-%Y', '%Y/%m/%d', '%m/%d/%Y'):
            try:
                parsed = datetime.strptime(value, fmt).date()
                return parsed.strftime('%B %d, %Y')
            except Exception:
                continue
        # Fallback to raw string
        return value
    return str(value)

def send_credentials_email(employee, username, password, request=None):
    """
    Send employee credentials via email
    
    Args:
        employee: Employee object
        username: Generated username
        password: Generated password (plain text)
        request: HttpRequest object for building absolute URLs
    """
    try:
        # Build the login URL
        if request:
            login_url = request.build_absolute_uri(reverse('login'))
        else:
            login_url = f"http://localhost:8000{reverse('login')}"
        
        # Prepare email context
        context = {
            'employee': employee,
            'username': username,
            'password': password,
            'login_url': login_url,
        }
        
        # Render email template
        html_message = render_to_string('user_interface/email_credentials.html', context)
        
        # Email subject
        subject = f'Welcome to e-Konek Pilipinas, Inc. - Your Login Credentials'
        
        # Email body (plain text fallback)
        plain_message = f"""
Welcome to e-Konek Pilipinas, Inc.!

Your employee registration has been completed successfully.

LOGIN CREDENTIALS:
Username: {username}
Password: {password}

IMPORTANT: Please save these credentials securely. They will not be displayed again.

Employee Information:
- Employee ID: {employee.employee_id}
- Department: {employee.department}
- Position: {employee.position}
- Company: {employee.company}
- Date Hired: {_format_date_for_email(employee.date_hired)}

You can now log in to the Employee Registry System using the credentials above.

If you have any questions, please contact your system administrator.

Best regards,
e-Konek Pilipinas, Inc.
Employee Registry System
        """
        
        # Send email
        send_mail(
            subject=subject,
            message=plain_message,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[employee.employee_email],
            html_message=html_message,
            fail_silently=False,
        )
        
        logger.info(f"Credentials email sent successfully to {employee.employee_email}")
        return True
        
    except Exception as e:
        logger.error(f"Failed to send credentials email to {employee.employee_email}: {str(e)}")
        return False
