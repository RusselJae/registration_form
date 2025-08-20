# Email Setup for Employee Registry System

This guide will help you set up Gmail to send employee credentials via email when new employees are registered.

## Prerequisites

1. A Gmail account
2. 2-Factor Authentication enabled on your Gmail account
3. An App Password generated for the application

## Step-by-Step Setup

### 1. Enable 2-Factor Authentication

1. Go to [Google Account settings](https://myaccount.google.com/)
2. Navigate to **Security**
3. Under "Signing in to Google," click on **2-Step Verification**
4. Follow the prompts to enable 2FA

### 2. Generate an App Password

1. Go to [Google Account settings](https://myaccount.google.com/)
2. Navigate to **Security**
3. Under "Signing in to Google," click on **App passwords**
4. Select **Mail** from the dropdown
5. Click **Generate**
6. Copy the 16-character password (it will look like: `abcd efgh ijkl mnop`)

### 3. Configure Email Settings

1. Open the `email_config.py` file in your project root
2. Replace the placeholder values:
   ```python
   GMAIL_EMAIL = 'your-actual-email@gmail.com'
   GMAIL_APP_PASSWORD = 'your-16-char-app-password'
   ```

### 4. Test the Configuration

1. Start your Django development server
2. Register a new employee
3. Check if the email is sent successfully
4. Check the Django console for any error messages

## Troubleshooting

### Common Issues

#### "SMTP Authentication failed"
- Make sure you're using the App Password, not your regular Gmail password
- Verify that 2FA is enabled on your Gmail account
- Check that the email address is correct

#### "Connection refused"
- Ensure your firewall allows outbound connections on port 587
- Check if your network blocks SMTP traffic

#### "Email sent but not received"
- Check the spam/junk folder
- Verify the recipient email address is correct
- Check Gmail's "Sent" folder to confirm the email was sent

### Alternative Configuration

For production environments, consider using environment variables:

1. Set environment variables:
   ```bash
   export GMAIL_EMAIL="your-email@gmail.com"
   export GMAIL_APP_PASSWORD="your-app-password"
   ```

2. Update `email_config.py`:
   ```python
   import os
   GMAIL_EMAIL = os.environ.get('GMAIL_EMAIL', 'your-email@gmail.com')
   GMAIL_APP_PASSWORD = os.environ.get('GMAIL_APP_PASSWORD', 'your-app-password')
   ```

## Security Notes

- **Never commit your actual email credentials to version control**
- **Use App Passwords instead of your main Gmail password**
- **Consider using environment variables in production**
- **Regularly rotate your App Passwords**

## Email Template Customization

The email template is located at `employee/templates/email_credentials.html`. You can customize:

- Company branding and colors
- Email content and layout
- Additional information to include
- Email styling and formatting

## Testing

To test the email functionality without registering actual employees:

1. Create a test employee in Django admin
2. Use the Django shell to test the email function:
   ```python
   python manage.py shell
   from employee.utils import send_credentials_email
   from employee.models import Employee
   
   employee = Employee.objects.first()
   send_credentials_email(employee, 'testuser', 'testpass')
   ```

## Support

If you encounter issues:

1. Check the Django console for error messages
2. Verify your Gmail settings
3. Test with a simple email first
4. Check Django's email documentation: https://docs.djangoproject.com/en/stable/topics/email/





