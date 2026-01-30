# Installation & Configuration Checklist

## ✅ Pre-Installation Checklist

- [ ] Python 3.8+ installed
- [ ] MySQL 5.7+ installed and running
- [ ] Redis 6.0+ installed and running
- [ ] Tesseract OCR installed
- [ ] Git installed
- [ ] At least 2GB free disk space

## ✅ Step 1: Environment Setup

- [ ] Clone repository
- [ ] Navigate to project directory
- [ ] Create virtual environment: `python -m venv venv`
- [ ] Activate virtual environment
- [ ] Upgrade pip: `pip install --upgrade pip`
- [ ] Install dependencies: `pip install -r requirements.txt`

## ✅ Step 2: Database Configuration

- [ ] Create MySQL database: `CREATE DATABASE abhisekit CHARACTER SET utf8mb4;`
- [ ] Create .env file from .env.example
- [ ] Configure database credentials in .env
- [ ] Run migrations: `python manage.py migrate`
- [ ] Verify database connection

## ✅ Step 3: External Services Configuration

### AWS S3
- [ ] Create AWS account
- [ ] Create S3 bucket: abhisekit-documents
- [ ] Configure bucket policy for public access
- [ ] Generate AWS access keys
- [ ] Add to .env: AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY

### Email Configuration
- [ ] Set up Gmail account or SMTP server
- [ ] Generate Gmail app password (if using Gmail)
- [ ] Add to .env: EMAIL_HOST_USER, EMAIL_HOST_PASSWORD
- [ ] Test email sending

### SMS Configuration (Twilio)
- [ ] Create Twilio account
- [ ] Get account SID and auth token
- [ ] Purchase phone number
- [ ] Add to .env: TWILIO credentials
- [ ] Test SMS sending

### Payment Gateway (Razorpay)
- [ ] Create Razorpay account
- [ ] Generate API keys
- [ ] Add to .env: RAZORPAY_KEY_ID, RAZORPAY_KEY_SECRET
- [ ] Test payment flow in sandbox mode

## ✅ Step 4: Local Configuration

- [ ] Create /home/ubuntu/alldocs directory
- [ ] Set proper permissions: `chmod 755 /home/ubuntu/alldocs`
- [ ] Create logs directory: `mkdir -p logs`
- [ ] Create media directory: `mkdir -p media`

## ✅ Step 5: Django Setup

- [ ] Generate secret key
- [ ] Update SECRET_KEY in .env
- [ ] Create superuser: `python manage.py createsuperuser`
- [ ] Collect static files: `python manage.py collectstatic`
- [ ] Run development server: `python manage.py runserver`
- [ ] Verify admin access: http://localhost:8000/admin

## ✅ Step 6: Testing

- [ ] Visit home page: http://localhost:8000
- [ ] Test registration flow (all 8 steps)
- [ ] Test file upload
- [ ] Test OTP sending (email & SMS)
- [ ] Test payment (sandbox mode)
- [ ] Check admin dashboard
- [ ] Verify files in S3 and /home/ubuntu/alldocs

## ✅ Step 7: Production Preparation

- [ ] Set DEBUG=False in .env
- [ ] Update ALLOWED_HOSTS
- [ ] Configure SSL/TLS certificate
- [ ] Set up reverse proxy (Nginx)
- [ ] Configure Gunicorn
- [ ] Set up database backups
- [ ] Configure monitoring and logging
- [ ] Enable security headers
- [ ] Test with production settings

## ✅ Step 8: Deployment

- [ ] Deploy to server/cloud
- [ ] Run migrations on production
- [ ] Create superuser on production
- [ ] Test all features
- [ ] Monitor logs
- [ ] Set up automated backups
- [ ] Configure email alerts

## 🐛 Troubleshooting Guide

| Issue | Solution |
|-------|----------|
| MySQL connection error | Check MySQL is running, verify credentials |
| Redis connection error | Check Redis is running with `redis-cli ping` |
| S3 upload fails | Verify AWS credentials and bucket permissions |
| OTP not sending | Check email/Twilio configuration |
| Static files 404 | Run `python manage.py collectstatic` |
| Permission denied | Check directory permissions with `ls -la` |
| Tesseract not found | Install: `sudo apt-get install tesseract-ocr` |

## 📋 Environment Variables Required

```env
# Django Core
SECRET_KEY=<generate-secure-key>
DEBUG=False
ALLOWED_HOSTS=localhost,127.0.0.1

# Database
DB_NAME=abhisekit
DB_USER=root
DB_PASSWORD=<your-password>
DB_HOST=localhost
DB_PORT=3306

# AWS S3
AWS_ACCESS_KEY_ID=<your-key>
AWS_SECRET_ACCESS_KEY=<your-secret>
AWS_STORAGE_BUCKET_NAME=abhisekit-documents
AWS_S3_REGION_NAME=ap-south-1

# Redis
REDIS_URL=redis://127.0.0.1:6379/1

# Email
EMAIL_HOST_USER=<your-email@gmail.com>
EMAIL_HOST_PASSWORD=<your-app-password>

# Twilio
TWILIO_ACCOUNT_SID=<your-sid>
TWILIO_AUTH_TOKEN=<your-token>
TWILIO_PHONE_NUMBER=<+your-number>

# Razorpay
RAZORPAY_KEY_ID=<your-key>
RAZORPAY_KEY_SECRET=<your-secret>

# Storage
DOCUMENTS_STORAGE_PATH=/home/ubuntu/alldocs
```

## 🎯 Verification Steps

1. **Database**: `python manage.py dbshell` (should connect)
2. **Redis**: `redis-cli ping` (should return PONG)
3. **S3**: Upload test file to verify
4. **Email**: Send test email from Django shell
5. **SMS**: Send test SMS from admin panel
6. **Payment**: Test Razorpay in sandbox mode
7. **OCR**: Test image upload with document

## 📞 Contact & Support

- **Email**: info@abhisekit.com
- **Phone**: +91 8800000000
- **Hours**: Mon-Fri, 9AM-6PM IST

---

**Last Updated**: January 28, 2024
**Project Version**: 1.0.0
