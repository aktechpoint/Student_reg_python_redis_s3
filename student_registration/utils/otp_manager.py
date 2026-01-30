import random
import string
from django.core.mail import send_mail
from django.conf import settings
from django.core.cache import cache
from datetime import datetime, timedelta
from twilio.rest import Client


class OTPManager:
    """Manage OTP generation and verification"""
    
    OTP_VALIDITY = 10  # minutes
    OTP_LENGTH = 6

    @staticmethod
    def generate_otp():
        """Generate a random 6-digit OTP"""
        return ''.join(random.choices(string.digits, k=OTPManager.OTP_LENGTH))

    @staticmethod
    def send_email_otp(email, otp):
        """Send OTP via email"""
        try:
            subject = 'Abhisekit Student Registration - Email Verification OTP'
            message = f"""
            Dear Student,
            
            Your OTP for email verification is: {otp}
            
            This OTP is valid for {OTPManager.OTP_VALIDITY} minutes.
            Please do not share this OTP with anyone.
            
            If you didn't request this OTP, please ignore this email.
            
            Regards,
            Abhisekit Student Registration System
            """
            
            send_mail(
                subject,
                message,
                settings.EMAIL_HOST_USER,
                [email],
                fail_silently=False,
            )
            return {'success': True, 'message': 'OTP sent to email'}
        except Exception as e:
            return {'success': False, 'error': str(e)}

    @staticmethod
    def send_sms_otp(phone, otp):
        """Send OTP via SMS using Twilio"""
        try:
            if not settings.TWILIO_ACCOUNT_SID:
                return {'success': False, 'error': 'SMS service not configured'}
            
            client = Client(settings.TWILIO_ACCOUNT_SID, settings.TWILIO_AUTH_TOKEN)
            message = client.messages.create(
                body=f"Your Abhisekit registration OTP is: {otp}. Valid for {OTPManager.OTP_VALIDITY} minutes.",
                from_=settings.TWILIO_PHONE_NUMBER,
                to=phone
            )
            return {'success': True, 'message': 'OTP sent to phone', 'message_id': message.sid}
        except Exception as e:
            return {'success': False, 'error': str(e)}

    @staticmethod
    def store_otp(identifier, otp, otp_type='email'):
        """Store OTP in cache with expiry"""
        cache_key = f"otp_{otp_type}_{identifier}"
        cache.set(cache_key, otp, timeout=OTPManager.OTP_VALIDITY * 60)
        return {'success': True, 'cache_key': cache_key}

    @staticmethod
    def verify_otp(identifier, provided_otp, otp_type='email'):
        """Verify the provided OTP"""
        cache_key = f"otp_{otp_type}_{identifier}"
        stored_otp = cache.get(cache_key)
        
        if not stored_otp:
            return {'success': False, 'error': 'OTP expired or not found'}
        
        if stored_otp == provided_otp:
            cache.delete(cache_key)  # Clear the OTP after verification
            return {'success': True, 'message': 'OTP verified successfully'}
        
        return {'success': False, 'error': 'Invalid OTP'}

    @staticmethod
    def get_otp_remaining_time(identifier, otp_type='email'):
        """Get remaining time for OTP validity"""
        cache_key = f"otp_{otp_type}_{identifier}"
        ttl = cache.ttl(cache_key)
        
        if ttl == -2:  # Key doesn't exist
            return {'success': False, 'error': 'OTP not found'}
        elif ttl == -1:  # Key exists but has no expiry
            return {'success': True, 'remaining_time': OTPManager.OTP_VALIDITY * 60}
        else:
            return {'success': True, 'remaining_time': ttl}


class SMSOTPService:
    """Alternative SMS service implementation (can be replaced with other providers)"""
    
    @staticmethod
    def send_otp(phone_number, otp):
        """Send OTP via SMS (implement your SMS provider here)"""
        # This is a placeholder. Replace with your actual SMS provider
        # Examples: AWS SNS, Twilio, Fast2SMS, etc.
        return OTPManager.send_sms_otp(phone_number, otp)
