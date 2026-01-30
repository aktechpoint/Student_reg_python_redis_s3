# Quick Start Guide

## Prerequisites
- Python 3.8+
- MySQL 5.7+
- Redis 6.0+
- Tesseract OCR

## Installation Steps

### 1. Install System Dependencies (Ubuntu/Debian)
```bash
sudo apt-get update
sudo apt-get install python3-dev python3-pip mysql-server redis-server tesseract-ocr
```

### 2. Clone and Setup Project
```bash
cd /path/to/project
chmod +x setup.sh
./setup.sh
```

### 3. Configure .env File
```bash
nano .env
```

Edit the following critical settings:
```
SECRET_KEY=generate-secure-key-with-django-secret-key-generator
DEBUG=False  # Set to False for production
DB_PASSWORD=your-mysql-password
AWS_ACCESS_KEY_ID=your-aws-key
AWS_SECRET_ACCESS_KEY=your-aws-secret
RAZORPAY_KEY_ID=your-razorpay-key
RAZORPAY_KEY_SECRET=your-razorpay-secret
```

### 4. Initialize Database
```bash
source venv/bin/activate

# Create MySQL database
mysql -u root -p -e "CREATE DATABASE abhisekit CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"

# Run migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser
```

### 5. Create Storage Directories
```bash
mkdir -p /home/ubuntu/alldocs
chmod 755 /home/ubuntu/alldocs
mkdir -p logs
```

### 6. Run Development Server
```bash
python manage.py runserver 0.0.0.0:8000
```

## Accessing the Application

- **Frontend**: http://localhost:8000
- **Admin Panel**: http://localhost:8000/admin
- **API Documentation**: Check urls.py for endpoints

## Common Commands

```bash
# Create superuser
python manage.py createsuperuser

# Make migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Collect static files
python manage.py collectstatic

# Run tests
python manage.py test

# Access Django shell
python manage.py shell

# Clear cache
python manage.py clear_cache
```

## Troubleshooting

### MySQL Connection Error
```bash
# Check if MySQL is running
sudo systemctl status mysql

# Start MySQL if not running
sudo systemctl start mysql

# Check credentials in .env
```

### Redis Connection Error
```bash
# Check if Redis is running
redis-cli ping

# Start Redis if not running
sudo systemctl start redis-server
```

### Static Files Not Loading
```bash
python manage.py collectstatic --clear --noinput
```

### Permission Denied on /home/ubuntu/alldocs
```bash
sudo mkdir -p /home/ubuntu/alldocs
sudo chown $USER:$USER /home/ubuntu/alldocs
sudo chmod 755 /home/ubuntu/alldocs
```

## Production Deployment

### Using Gunicorn + Nginx

1. **Install Gunicorn**
   ```bash
   pip install gunicorn
   ```

2. **Create Systemd Service** (`/etc/systemd/system/abhisekit.service`)
   ```ini
   [Unit]
   Description=Abhisekit Student Registration
   After=network.target
   
   [Service]
   Type=notify
   User=www-data
   WorkingDirectory=/path/to/project
   ExecStart=/path/to/project/venv/bin/gunicorn \
       --workers 4 \
       --bind unix:/path/to/project/abhisekit.sock \
       abhisekit.wsgi:application
   
   [Install]
   WantedBy=multi-user.target
   ```

3. **Start Service**
   ```bash
   sudo systemctl start abhisekit
   sudo systemctl enable abhisekit
   ```

4. **Configure Nginx** (reverse proxy)
   ```nginx
   upstream abhisekit {
       server unix:/path/to/project/abhisekit.sock fail_timeout=0;
   }
   
   server {
       listen 80;
       server_name your-domain.com;
       client_max_body_size 10M;
       
       location / {
           proxy_pass http://abhisekit;
           proxy_set_header Host $host;
           proxy_set_header X-Real-IP $remote_addr;
       }
       
       location /static/ {
           alias /path/to/project/staticfiles/;
           expires 30d;
       }
       
       location /media/ {
           alias /path/to/project/media/;
       }
   }
   ```

## Support

For issues and help:
- Check README.md for detailed documentation
- Visit: https://docs.djangoproject.com/
- Contact: info@abhisekit.com
