"""
Abhisekit Student Registration System - Settings Guide

This file contains configuration templates for different environments.
Copy relevant settings to your .env file.
"""

# ============================================================================
# DEVELOPMENT SETTINGS
# ============================================================================
# Use these settings for local development

DEVELOPMENT_SETTINGS = """
SECRET_KEY=django-insecure-development-key-change-in-production
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1,0.0.0.0

DB_ENGINE=django.db.backends.mysql
DB_NAME=abhisekit
DB_USER=root
DB_PASSWORD=root
DB_HOST=localhost
DB_PORT=3306

AWS_ACCESS_KEY_ID=
AWS_SECRET_ACCESS_KEY=
AWS_STORAGE_BUCKET_NAME=
AWS_S3_REGION_NAME=ap-south-1

REDIS_URL=redis://127.0.0.1:6379/1

EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=
EMAIL_HOST_PASSWORD=

TWILIO_ACCOUNT_SID=
TWILIO_AUTH_TOKEN=
TWILIO_PHONE_NUMBER=

RAZORPAY_KEY_ID=
RAZORPAY_KEY_SECRET=

DOCUMENTS_STORAGE_PATH=/home/ubuntu/alldocs
"""

# ============================================================================
# PRODUCTION SETTINGS
# ============================================================================
# Use these settings for production deployment

PRODUCTION_SETTINGS = """
SECRET_KEY=<generate-with-django-secret-key-generator>
DEBUG=False
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com

DB_ENGINE=django.db.backends.mysql
DB_NAME=abhisekit_prod
DB_USER=<production-user>
DB_PASSWORD=<strong-password>
DB_HOST=<database-host>
DB_PORT=3306

AWS_ACCESS_KEY_ID=<your-aws-key>
AWS_SECRET_ACCESS_KEY=<your-aws-secret>
AWS_STORAGE_BUCKET_NAME=abhisekit-documents-prod
AWS_S3_REGION_NAME=ap-south-1

REDIS_URL=redis://<redis-host>:6379/1

EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=noreply@yourcompany.com
EMAIL_HOST_PASSWORD=<app-password>

TWILIO_ACCOUNT_SID=<your-sid>
TWILIO_AUTH_TOKEN=<your-token>
TWILIO_PHONE_NUMBER=<verified-number>

RAZORPAY_KEY_ID=<production-key>
RAZORPAY_KEY_SECRET=<production-secret>

DOCUMENTS_STORAGE_PATH=/var/www/abhisekit/docs
"""

# ============================================================================
# TESTING SETTINGS
# ============================================================================
# Use these settings for testing

TESTING_SETTINGS = """
SECRET_KEY=test-secret-key
DEBUG=True
ALLOWED_HOSTS=*

DB_ENGINE=django.db.backends.sqlite3
DB_NAME=test_db.sqlite3

AWS_ACCESS_KEY_ID=test-key
AWS_SECRET_ACCESS_KEY=test-secret
AWS_STORAGE_BUCKET_NAME=test-bucket

REDIS_URL=redis://127.0.0.1:6379/2

EMAIL_BACKEND=django.core.mail.backends.locmem.EmailBackend

TWILIO_ACCOUNT_SID=test-sid
TWILIO_AUTH_TOKEN=test-token
TWILIO_PHONE_NUMBER=+15551234567

RAZORPAY_KEY_ID=rzp_test_key
RAZORPAY_KEY_SECRET=test-secret

DOCUMENTS_STORAGE_PATH=/tmp/test_docs
"""

# ============================================================================
# ENVIRONMENT-SPECIFIC DATABASE SETTINGS
# ============================================================================

"""
MySQL Configuration
- Version: 5.7+ or 8.0
- Encoding: utf8mb4
- Collation: utf8mb4_unicode_ci

Create database:
    CREATE DATABASE abhisekit CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

Create production user:
    CREATE USER 'abhisekit'@'localhost' IDENTIFIED BY 'strong_password';
    GRANT ALL PRIVILEGES ON abhisekit.* TO 'abhisekit'@'localhost';
    FLUSH PRIVILEGES;

Backup database:
    mysqldump -u root -p abhisekit > backup.sql

Restore database:
    mysql -u root -p abhisekit < backup.sql
"""

# ============================================================================
# AWS S3 CONFIGURATION GUIDE
# ============================================================================

"""
1. Create S3 Bucket:
   - Name: abhisekit-documents (or production name)
   - Region: ap-south-1
   - Block all public access: Yes (unless using CloudFront)

2. Bucket Policy (for public access if needed):
   {
       "Version": "2012-10-17",
       "Statement": [
           {
               "Sid": "PublicRead",
               "Effect": "Allow",
               "Principal": "*",
               "Action": "s3:GetObject",
               "Resource": "arn:aws:s3:::abhisekit-documents/*"
           }
       ]
   }

3. Create IAM User:
   - Policy: AmazonS3FullAccess
   - Generate Access Keys
   - Add to .env

4. Enable Versioning (optional):
   - For backup and recovery

5. Set Lifecycle Rules (optional):
   - Archive old files after 90 days
   - Delete after 1 year
"""

# ============================================================================
# REDIS CONFIGURATION GUIDE
# ============================================================================

"""
Redis Setup:
1. Install: sudo apt-get install redis-server
2. Start: redis-server
3. Test: redis-cli ping (should return PONG)

Redis Configuration file (/etc/redis/redis.conf):
- save 900 1
- save 300 10
- save 60 10000
- maxmemory 256mb
- maxmemory-policy allkeys-lru

For production, use:
- persistant storage
- password authentication
- Sentinel for high availability
- Cluster for scaling
"""

# ============================================================================
# EMAIL CONFIGURATION GUIDE
# ============================================================================

"""
Gmail Setup:
1. Enable 2-Factor Authentication
2. Generate App Password: https://myaccount.google.com/apppasswords
3. Use app password in EMAIL_HOST_PASSWORD

Other Providers:
- SendGrid
- Mailgun
- AWS SES
- Brevo

Email Templates:
- Welcome email
- OTP verification email
- Payment confirmation email
- Registration complete email
"""

# ============================================================================
# TWILIO SMS CONFIGURATION GUIDE
# ============================================================================

"""
Twilio Setup:
1. Create account at https://www.twilio.com
2. Get Account SID and Auth Token
3. Purchase or verify phone number
4. Add credentials to .env

SMS Templates:
- OTP: "Your Abhisekit registration OTP is: {otp}"
- Verification: "Thank you for verifying your phone number"
- Payment: "Payment of ₹{amount} received. Ref: {txn_id}"
"""

# ============================================================================
# RAZORPAY PAYMENT CONFIGURATION GUIDE
# ============================================================================

"""
Razorpay Setup:
1. Create account at https://razorpay.com
2. Get Key ID and Key Secret from Settings
3. Switch to LIVE mode for production
4. Add credentials to .env

Payment Settings:
- Currency: INR
- Amount: ₹500 (configurable)
- Methods: Card, UPI, NetBanking, Wallet

Test Mode:
- Use test credentials
- Test card: 4111 1111 1111 1111
- Any future date and CVV works
"""

# ============================================================================
# SECURITY CHECKLIST
# ============================================================================

"""
Before Production Deployment:

1. Change SECRET_KEY
   - Generate with: python -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())'

2. Set DEBUG=False
   - Hides sensitive error details

3. Configure ALLOWED_HOSTS
   - Add your domain names

4. Enable HTTPS/SSL
   - Use certificate from Let's Encrypt
   - Configure in Nginx/Apache

5. Set secure cookies
   - SESSION_COOKIE_SECURE=True
   - CSRF_COOKIE_SECURE=True
   - SESSION_COOKIE_HTTPONLY=True

6. Configure CORS
   - If using API from different domain
   - Use django-cors-headers package

7. Set up rate limiting
   - Use django-ratelimit or similar

8. Configure logging
   - Log all authentication attempts
   - Log file uploads
   - Log payment transactions

9. Regular backups
   - Database
   - User uploads
   - Configuration files

10. Security headers
    - X-Frame-Options: DENY
    - X-Content-Type-Options: nosniff
    - X-XSS-Protection: 1; mode=block
"""

# ============================================================================
# PERFORMANCE TUNING
# ============================================================================

"""
Database Optimization:
- Add indexes on frequently queried fields
- Use select_related() for foreign keys
- Use prefetch_related() for reverse relations
- Cache frequent queries

Redis Configuration:
- Increase maxmemory if needed
- Use RDB persistence for backups
- Monitor memory usage

Static Files:
- Use CDN for image delivery
- Enable gzip compression
- Set cache headers

Image Optimization:
- Resize large uploads
- Compress before storage
- Use WebP format

Code Optimization:
- Profile slow views
- Cache expensive operations
- Optimize database queries
"""

# ============================================================================
# MONITORING & LOGGING
# ============================================================================

"""
Logging Setup:
- Application logs: logs/debug.log
- Web server logs: /var/log/nginx/
- Database logs: /var/log/mysql/
- System logs: /var/log/syslog

Monitoring Tools:
- Sentry for error tracking
- New Relic for performance monitoring
- Datadog for infrastructure monitoring
- ELK Stack for log analysis

Alerts:
- High error rate
- Database connection failures
- Payment processing failures
- S3 upload errors
- Disk space warnings
"""

# ============================================================================
# DEPLOYMENT COMMANDS
# ============================================================================

"""
Development:
$ python manage.py runserver

Production (Gunicorn):
$ gunicorn -w 4 -b 0.0.0.0:8000 abhisekit.wsgi:application

Docker:
$ docker-compose up -d

With Nginx:
$ sudo systemctl restart nginx
$ sudo systemctl restart abhisekit

Migrations:
$ python manage.py makemigrations
$ python manage.py migrate

Static Files:
$ python manage.py collectstatic --clear --noinput

Superuser:
$ python manage.py createsuperuser

Shell:
$ python manage.py shell

Tests:
$ python manage.py test
"""

if __name__ == "__main__":
    print("Settings Guide for Abhisekit Student Registration System")
    print("\nFor development, use DEVELOPMENT_SETTINGS")
    print("For production, use PRODUCTION_SETTINGS")
    print("For testing, use TESTING_SETTINGS")
    print("\nSee comments above for detailed configuration instructions")
