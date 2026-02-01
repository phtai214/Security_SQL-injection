# Database Configuration Example
# Copy this file to config.py and update with your actual credentials
# DO NOT commit config.py to version control!

DATABASE_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'your_password_here',  # Change this!
    'database': 'security_demo'
}

# Flask Secret Key
# Generate a new secret key for production: python -c "import secrets; print(secrets.token_hex(16))"
SECRET_KEY = 'your_secret_key_here'  # Change this!

# Security Mode
# False = Vulnerable mode (for demonstration)
# True = Secure mode (with protections)
SECURITY_MODE = False
