from django.core.mail import EmailMessage
from django.conf import settings
from django.template.loader import render_to_string
import logging

logger = logging.getLogger(__name__)


class EmailService:
    """Handle all email communications"""
    
    INSTITUTE_NAME = "Abhisekit"
    INSTITUTE_EMAIL = settings.EMAIL_HOST_USER
    
    @staticmethod
    def send_welcome_email(student):
        """Send welcome email after registration"""
        try:
            subject = f"Welcome to {EmailService.INSTITUTE_NAME} - Registration Started"
            
            context = {
                'first_name': student.first_name,
                'registration_id': student.registration_id,
                'institute_name': EmailService.INSTITUTE_NAME,
            }
            
            html_message = render_to_string('emails/welcome.html', context)
            
            email = EmailMessage(
                subject=subject,
                body=html_message,
                from_email=EmailService.INSTITUTE_EMAIL,
                to=[student.email],
            )
            email.content_subtype = 'html'
            email.send(fail_silently=False)
            
            return {'success': True, 'message': 'Welcome email sent'}
        except Exception as e:
            logger.error(f'Welcome email failed for {student.email}: {str(e)}')
            return {'success': False, 'error': str(e)}
    
    @staticmethod
    def send_registration_certificate(student, education, address, pdf_file, password):
        """Send registration certificate via email"""
        try:
            subject = f"Your {EmailService.INSTITUTE_NAME} Registration Certificate - ID: {student.registration_id}"
            
            context = {
                'first_name': student.first_name,
                'registration_id': student.registration_id,
                'institute_name': EmailService.INSTITUTE_NAME,
                'password': password,
            }
            
            html_message = render_to_string('emails/certificate.html', context)
            
            email = EmailMessage(
                subject=subject,
                body=html_message,
                from_email=EmailService.INSTITUTE_EMAIL,
                to=[student.email],
            )
            email.content_subtype = 'html'
            
            # Attach PDF
            filename = f"{student.registration_id}_certificate.pdf"
            email.attach(filename, pdf_file.read(), 'application/pdf')
            
            email.send(fail_silently=False)
            
            logger.info(f'Certificate email sent to {student.email}')
            return {'success': True, 'message': 'Certificate email sent'}
        except Exception as e:
            logger.error(f'Certificate email failed for {student.email}: {str(e)}')
            return {'success': False, 'error': str(e)}
    
    @staticmethod
    def send_verification_reminder(student):
        """Send verification reminder email"""
        try:
            subject = f"Complete Your {EmailService.INSTITUTE_NAME} Registration"
            
            context = {
                'first_name': student.first_name,
                'registration_id': student.registration_id,
                'institute_name': EmailService.INSTITUTE_NAME,
            }
            
            html_message = render_to_string('emails/verification_reminder.html', context)
            
            email = EmailMessage(
                subject=subject,
                body=html_message,
                from_email=EmailService.INSTITUTE_EMAIL,
                to=[student.email],
            )
            email.content_subtype = 'html'
            email.send(fail_silently=False)
            
            return {'success': True, 'message': 'Reminder email sent'}
        except Exception as e:
            logger.error(f'Reminder email failed for {student.email}: {str(e)}')
            return {'success': False, 'error': str(e)}
