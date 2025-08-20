# Email Configuration for Employee Registry System
# 
# To use Gmail for sending emails, you need to:
# 1. Enable 2-Factor Authentication on your Gmail account
# 2. Generate an App Password (not your regular password)
# 3. Update the settings below

# Gmail Configuration
GMAIL_EMAIL = 'neroooo27@gmail.com'  # Replace with your Gmail address
GMAIL_APP_PASSWORD = 'hoaa nieg zfck sbqb'  # Replace with your Gmail app password

# Alternative: Use environment variables (recommended for production)
# import os
# GMAIL_EMAIL = os.environ.get('GMAIL_EMAIL', 'your-email@gmail.com')
# GMAIL_APP_PASSWORD = os.environ.get('GMAIL_APP_PASSWORD', 'your-app-password')

# Instructions for Gmail App Password:
# 1. Go to your Google Account settings
# 2. Navigate to Security
# 3. Under "Signing in to Google," select "App passwords"
# 4. Generate a new app password for "Mail"
# 5. Use the generated 16-character password below

# Note: Never commit your actual email credentials to version control!
# For production, use environment variables or a secure configuration management system.





