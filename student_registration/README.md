# Abhisekit - Student Registration System

A comprehensive Django-based student registration platform with multi-step form, AI-powered document validation, S3 cloud storage, OTP verification, and integrated payment gateway.

## Features

### 🎓 Registration Process
- **8-Step Registration Workflow**
  1. Basic Details (Personal Information)
  2. Education Details (10th, 12th, Graduation, Post-Graduation)
  3. Address Details (Permanent & Current)
  4. Photo & Signature Upload
  5. Registration Preview
  6. OTP Verification (Email & SMS)
  7. Payment Processing
  8. Success & Confirmation

### 📁 Document Management
- Support for multiple document types:
  - Aadhar Card
  - PAN Number
  - 10th & 12th Marksheets & Certificates
  - Graduation Documents
  - Post-Graduation Documents
  - Photo & Signature

- **Dual Storage System:**
  - AWS S3 Bucket (Cloud Storage)
  - Local Linux System (`/home/ubuntu/alldocs`)
  - Student folder structure: `{REG_ID}_{STUDENT_NAME}/`

### 🤖 AI Features
- **Document OCR**: Extract text from document images
- **Document Type Validation**: Verify Aadhar and PAN documents
- **Face Detection**: Validate photo has clear face
- **Image Quality Enhancement**: CLAHE for better OCR
- **Signature Validation**: Ensure signature is not blank

### 🔐 Security & Verification
- **OTP Verification**: Email & SMS OTP support
- **Secure File Upload**: File type and size validation
- **PCI DSS Compliant**: Razorpay payment integration
- **Data Encryption**: SSL/TLS support
- **Image Scanning**: Real-time photo validation

### 💳 Payment Gateway
- **Razorpay Integration**
- Multiple payment methods: Credit/Debit Card, UPI, Net Banking
- Secure payment callback handling
- Transaction logging and verification

### 🚀 Performance
- **Redis Caching**: Session and cache management
- **MySQL Database**: Efficient data storage
- **File Upload Progress**: Real-time progress tracking
- **Background Tasks**: Celery support (optional)

## Installation

### Prerequisites
- Python 3.8+
- MySQL Server
- Redis Server
- Tesseract OCR
- AWS Account (for S3)
- Razorpay Account (for payments)
- Twilio Account (for SMS)

### Setup Steps

1. **Clone the Repository**
   ```bash
   git clone <repository-url>
   cd student_registration
   ```

2. **Create Virtual Environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Install Tesseract OCR**
   ```bash
   # On Ubuntu/Debian
   sudo apt-get install tesseract-ocr
   
   # On macOS
   brew install tesseract
   
   # On Windows
   # Download from: https://github.com/UB-Mannheim/tesseract/wiki
   ```

5. **Configure Environment**
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

6. **Database Setup**
   ```bash
   # Create MySQL Database
   mysql -u root -p -e "CREATE DATABASE abhisekit CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"
   
   # Run Migrations
   python manage.py migrate
   ```

7. **Create Superuser**
   ```bash
   python manage.py createsuperuser
   ```

8. **Create Storage Directories**
   ```bash
   mkdir -p /home/ubuntu/alldocs
   mkdir -p logs
   python manage.py collectstatic --noinput
   ```

9. **Run Development Server**
   ```bash
   python manage.py runserver
   ```

Visit: http://localhost:8000

## Configuration

### Environment Variables (.env)

```env
# Django
SECRET_KEY=your-secret-key
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# Database
DB_NAME=abhisekit
DB_USER=root
DB_PASSWORD=your-password
DB_HOST=localhost

# AWS S3
AWS_ACCESS_KEY_ID=your-key
AWS_SECRET_ACCESS_KEY=your-secret
AWS_STORAGE_BUCKET_NAME=abhisekit-documents
AWS_S3_REGION_NAME=ap-south-1

# Redis
REDIS_URL=redis://127.0.0.1:6379/1

# Email (Gmail)
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password

# Twilio SMS
TWILIO_ACCOUNT_SID=your-sid
TWILIO_AUTH_TOKEN=your-token
TWILIO_PHONE_NUMBER=+your-number

# Razorpay
RAZORPAY_KEY_ID=your-key
RAZORPAY_KEY_SECRET=your-secret

# Local Storage
DOCUMENTS_STORAGE_PATH=/home/ubuntu/alldocs
```

## API Endpoints

### Registration Endpoints
- `POST /students/step-1/` - Basic Details
- `POST /students/step-2/<reg_id>/` - Education Details
- `POST /students/step-3/<reg_id>/` - Address Details
- `POST /students/step-4/<reg_id>/` - Photo & Signature
- `GET /students/step-5/<reg_id>/` - Preview
- `POST /students/step-6/<reg_id>/` - OTP Verification
- `POST /students/step-7/<reg_id>/` - Payment
- `GET /students/success/<reg_id>/` - Success Page

### Utility Endpoints
- `POST /students/validate-aadhar/` - Validate Aadhar
- `POST /students/validate-pan/` - Validate PAN
- `GET /students/upload-progress/` - Check upload progress
- `POST /students/payment-callback/` - Payment callback

## Database Schema

### Student Model
- registration_id (unique)
- email, phone
- personal details (name, DOB, gender, nationality)
- address details
- aadhar, pan
- photo, signature
- verification status
- payment info

### Related Models
- Education (10th, 12th, Graduation, Post-Graduation)
- Address (Permanent & Current)
- OTPVerification
- Payment

## File Structure

```
student_registration/
├── abhisekit/              # Project settings
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
├── students/               # Registration app
│   ├── models.py
│   ├── forms.py
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
├── utils/                  # Utility modules
│   ├── file_manager.py     # S3 & Local storage
│   ├── otp_manager.py      # OTP handling
│   ├── image_processor.py  # AI image processing
│   ├── payment_manager.py  # Razorpay integration
├── templates/              # HTML templates
│   ├── base.html
│   ├── index.html
│   ├── students/
│       ├── step_1.html     # Basic details
│       ├── step_2.html     # Education
│       ├── step_3.html     # Address
│       ├── step_4.html     # Photo/Signature
│       ├── step_5.html     # Preview
│       ├── step_6.html     # OTP
│       ├── step_7.html     # Payment
│       ├── step_8.html     # Success
├── static/                 # Static files
│   ├── css/
│   ├── js/
├── media/                  # User uploads
├── logs/                   # Application logs
├── manage.py
├── requirements.txt
├── .env.example
└── README.md
```

## Usage

### For Students
1. Visit http://localhost:8000
2. Click "Start Registration"
3. Follow the 8-step registration process
4. Fill in all required information
5. Verify email and phone with OTP
6. Complete payment
7. Receive confirmation

### For Admin
1. Visit http://localhost:8000/admin
2. Login with superuser credentials
3. View and manage student registrations
4. Monitor document uploads
5. Track payment status
6. Verify student applications

## Troubleshooting

### Common Issues

**Database Connection Error**
```bash
# Ensure MySQL is running
sudo systemctl start mysql
# Check credentials in .env
```

**S3 Upload Fails**
```bash
# Verify AWS credentials
# Check S3 bucket permissions
# Ensure bucket exists in specified region
```

**OTP Not Sending**
```bash
# Check email/Twilio configuration
# Verify API keys are correct
# Check email app password for Gmail
```

**File Upload Error**
```bash
# Check /home/ubuntu/alldocs exists and has write permission
# chmod 755 /home/ubuntu/alldocs
# Verify file size limits in settings.py
```

## Performance Optimization

- Enable Redis caching for sessions
- Use WhiteNoise for static files
- Implement CDN for S3 assets
- Use Gunicorn with multiple workers
- Enable compression in nginx
- Configure database connection pooling

## Security Best Practices

- Set `DEBUG=False` in production
- Change SECRET_KEY to a secure value
- Use HTTPS/SSL certificates
- Enable CSRF protection (enabled by default)
- Implement rate limiting
- Regular security updates
- Monitor error logs

## Deployment

### Using Gunicorn
```bash
gunicorn abhisekit.wsgi:application --bind 0.0.0.0:8000 --workers 4
```

### Using Docker
```dockerfile
FROM python:3.9
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["gunicorn", "abhisekit.wsgi:application", "--bind", "0.0.0.0:8000"]
```

### Using Nginx (Reverse Proxy)
```nginx
upstream abhisekit {
    server 127.0.0.1:8000;
}

server {
    listen 80;
    server_name your-domain.com;
    
    location / {
        proxy_pass http://abhisekit;
    }
    
    location /static/ {
        alias /path/to/static/;
    }
}
```

## Support

For issues and questions:
- Email: abhishek_ps2602mth02@iitp.ac.in
- Phone: +91 7739441777
- Live Chat: Available on website

## License

This project is proprietary. All rights reserved.

## Credits

Developed with Django, Tailwind CSS, Razorpay, and AWS technologies.
