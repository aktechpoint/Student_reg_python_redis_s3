from django.db import models
from django.core.validators import FileExtensionValidator, MaxValueValidator, MinValueValidator
from django.utils import timezone
import uuid
import os


class Student(models.Model):
    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('submitted', 'Submitted'),
        ('verified', 'Verified'),
        ('rejected', 'Rejected'),
        ('payment_pending', 'Payment Pending'),
        ('completed', 'Completed'),
    ]

    registration_id = models.CharField(max_length=20, unique=True, editable=False)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20)
    
    # Basic Details
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    date_of_birth = models.DateField()
    gender = models.CharField(max_length=20, choices=[('M', 'Male'), ('F', 'Female'), ('O', 'Other')])
    nationality = models.CharField(max_length=100, default='Indian')
    
    # Address Details
    address_line1 = models.CharField(max_length=255)
    address_line2 = models.CharField(max_length=255, blank=True)
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    postal_code = models.CharField(max_length=20)
    country = models.CharField(max_length=100, default='India')
    
    # Documents
    aadhar_number = models.CharField(max_length=20, unique=True)
    pan_number = models.CharField(max_length=20, unique=True)
    
    # Photos and Signatures
    photo = models.ImageField(upload_to='photos/%Y/%m/%d/')
    signature = models.ImageField(upload_to='signatures/%Y/%m/%d/')
    
    # Status and Metadata
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='draft')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    submitted_at = models.DateTimeField(null=True, blank=True)
    
    # OTP Verification
    email_verified = models.BooleanField(default=False)
    phone_verified = models.BooleanField(default=False)
    
    # Payment
    payment_id = models.CharField(max_length=100, blank=True)
    amount_paid = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.registration_id})"

    def save(self, *args, **kwargs):
        if not self.registration_id:
            # Generate unique registration ID
            self.registration_id = self.generate_registration_id()
        super().save(*args, **kwargs)

    @staticmethod
    def generate_registration_id():
        return f"REG{timezone.now().strftime('%Y%m%d')}{str(uuid.uuid4().int)[:8]}"


class Education(models.Model):
    EDUCATION_CHOICES = [
        ('10th', '10th Standard'),
        ('12th', '12th Standard'),
        ('graduation', 'Graduation'),
        ('post_graduation', 'Post-Graduation'),
    ]

    student = models.OneToOneField(Student, on_delete=models.CASCADE, related_name='education')
    
    # 10th Standard
    class_10_board = models.CharField(max_length=100, blank=True)
    class_10_year = models.IntegerField(blank=True, null=True, validators=[MinValueValidator(1990), MaxValueValidator(timezone.now().year)])
    class_10_percentage = models.DecimalField(max_digits=5, decimal_places=2, blank=True, null=True, validators=[MinValueValidator(0), MaxValueValidator(100)])
    class_10_certificate = models.FileField(upload_to='education/10th/%Y/%m/%d/', blank=True, validators=[FileExtensionValidator(allowed_extensions=['pdf', 'jpg', 'jpeg', 'png'])])
    class_10_marksheet = models.FileField(upload_to='education/10th_marksheet/%Y/%m/%d/', blank=True, validators=[FileExtensionValidator(allowed_extensions=['pdf', 'jpg', 'jpeg', 'png'])])
    
    # 12th Standard
    class_12_board = models.CharField(max_length=100, blank=True)
    class_12_year = models.IntegerField(blank=True, null=True, validators=[MinValueValidator(1990), MaxValueValidator(timezone.now().year)])
    class_12_percentage = models.DecimalField(max_digits=5, decimal_places=2, blank=True, null=True, validators=[MinValueValidator(0), MaxValueValidator(100)])
    class_12_certificate = models.FileField(upload_to='education/12th/%Y/%m/%d/', blank=True, validators=[FileExtensionValidator(allowed_extensions=['pdf', 'jpg', 'jpeg', 'png'])])
    class_12_marksheet = models.FileField(upload_to='education/12th_marksheet/%Y/%m/%d/', blank=True, validators=[FileExtensionValidator(allowed_extensions=['pdf', 'jpg', 'jpeg', 'png'])])
    
    # Graduation
    graduation_university = models.CharField(max_length=150, blank=True)
    graduation_degree = models.CharField(max_length=100, blank=True)
    graduation_field = models.CharField(max_length=100, blank=True)
    graduation_year = models.IntegerField(blank=True, null=True, validators=[MinValueValidator(1990), MaxValueValidator(timezone.now().year)])
    graduation_cgpa = models.DecimalField(max_digits=5, decimal_places=2, blank=True, null=True, validators=[MinValueValidator(0), MaxValueValidator(10)])
    graduation_certificate = models.FileField(upload_to='education/graduation/%Y/%m/%d/', blank=True, validators=[FileExtensionValidator(allowed_extensions=['pdf', 'jpg', 'jpeg', 'png'])])
    graduation_marksheet = models.FileField(upload_to='education/graduation_marksheet/%Y/%m/%d/', blank=True, validators=[FileExtensionValidator(allowed_extensions=['pdf', 'jpg', 'jpeg', 'png'])])
    
    # Post-Graduation
    post_graduation_university = models.CharField(max_length=150, blank=True)
    post_graduation_degree = models.CharField(max_length=100, blank=True)
    post_graduation_field = models.CharField(max_length=100, blank=True)
    post_graduation_year = models.IntegerField(blank=True, null=True, validators=[MinValueValidator(1990), MaxValueValidator(timezone.now().year)])
    post_graduation_cgpa = models.DecimalField(max_digits=5, decimal_places=2, blank=True, null=True, validators=[MinValueValidator(0), MaxValueValidator(10)])
    post_graduation_certificate = models.FileField(upload_to='education/post_graduation/%Y/%m/%d/', blank=True, validators=[FileExtensionValidator(allowed_extensions=['pdf', 'jpg', 'jpeg', 'png'])])
    post_graduation_marksheet = models.FileField(upload_to='education/post_graduation_marksheet/%Y/%m/%d/', blank=True, validators=[FileExtensionValidator(allowed_extensions=['pdf', 'jpg', 'jpeg', 'png'])])
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Education - {self.student.first_name} {self.student.last_name}"


class Address(models.Model):
    student = models.OneToOneField(Student, on_delete=models.CASCADE, related_name='address')
    
    # Permanent Address
    permanent_address_line1 = models.CharField(max_length=255)
    permanent_address_line2 = models.CharField(max_length=255, blank=True)
    permanent_city = models.CharField(max_length=100)
    permanent_state = models.CharField(max_length=100)
    permanent_postal_code = models.CharField(max_length=20)
    permanent_country = models.CharField(max_length=100, default='India')
    
    # Current Address (if different)
    same_as_permanent = models.BooleanField(default=True)
    current_address_line1 = models.CharField(max_length=255, blank=True)
    current_address_line2 = models.CharField(max_length=255, blank=True)
    current_city = models.CharField(max_length=100, blank=True)
    current_state = models.CharField(max_length=100, blank=True)
    current_postal_code = models.CharField(max_length=20, blank=True)
    current_country = models.CharField(max_length=100, blank=True, default='India')
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Address - {self.student.first_name} {self.student.last_name}"


class OTPVerification(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    phone_otp = models.CharField(max_length=6)
    email_otp = models.CharField(max_length=6)
    phone_otp_created = models.DateTimeField(null=True, blank=True)
    email_otp_created = models.DateTimeField(null=True, blank=True)
    phone_verified_at = models.DateTimeField(null=True, blank=True)
    email_verified_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"OTP - {self.student.registration_id}"


class Payment(models.Model):
    PAYMENT_STATUS = [
        ('pending', 'Pending'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
        ('refunded', 'Refunded'),
    ]

    student = models.OneToOneField(Student, on_delete=models.CASCADE, related_name='payment')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_gateway = models.CharField(max_length=50, default='razorpay')
    payment_id = models.CharField(max_length=100, unique=True)
    status = models.CharField(max_length=20, choices=PAYMENT_STATUS, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"Payment - {self.student.registration_id} - {self.status}"
