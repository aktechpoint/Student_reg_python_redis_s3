from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.http import require_POST, require_GET
from django.views.decorators.csrf import csrf_exempt
from django.utils import timezone
from django.core.cache import cache
from datetime import datetime, timedelta
import json
from io import BytesIO
import logging

from .models import Student, Education, Address, OTPVerification, Payment
from .forms import BasicDetailsForm, EducationDetailsForm, AddressDetailsForm, PhotoSignatureForm
from utils.file_manager import FileManager
from utils.otp_manager import OTPManager
from utils.image_processor import ImageValidator, FaceDetection, SignatureValidation
from utils.payment_manager import PaymentService
from utils.pdf_generator import CertificateService
from utils.email_service import EmailService

logger = logging.getLogger(__name__)


class RegistrationWorkflow:
    """Handle multi-step registration workflow"""
    
    STEPS = {
        1: 'basic_details',
        2: 'education_details',
        3: 'address_details',
        4: 'photo_signature',
        5: 'preview',
        6: 'otp_verification',
        7: 'payment',
        8: 'success',
    }

    @staticmethod
    def get_step_name(step):
        return RegistrationWorkflow.STEPS.get(step, 'basic_details')

    @staticmethod
    def get_session_key(registration_id, key):
        return f"registration_{registration_id}_{key}"


def index(request):
    """Home page"""
    context = {
        'institute_name': 'Abhisekit',
        'tagline': 'Professional Student Registration System'
    }
    return render(request, 'index.html', context)


def registration_step_1(request):
    """Basic Details Step"""
    if request.method == 'POST':
        form = BasicDetailsForm(request.POST)
        if form.is_valid():
            # Check if student already exists
            if Student.objects.filter(email=form.cleaned_data['email']).exists():
                messages.error(request, 'An account with this email already exists.')
                return render(request, 'students/step_1.html', {'form': form})
            
            # Create student
            student = form.save()
            
            # Create related objects
            Education.objects.create(student=student)
            Address.objects.create(student=student)
            OTPVerification.objects.create(student=student, phone_otp='', email_otp='')
            Payment.objects.create(student=student, amount=PaymentService().get_amount())
            
            messages.success(request, 'Basic details saved successfully.')
            return redirect('registration_step_2', registration_id=student.registration_id)
    else:
        form = BasicDetailsForm()
    
    context = {
        'form': form,
        'step': 1,
        'total_steps': 8,
        'step_title': 'Basic Details'
    }
    return render(request, 'students/step_1.html', context)


def registration_step_2(request, registration_id):
    """Education Details Step"""
    student = get_object_or_404(Student, registration_id=registration_id)
    education = student.education
    
    if request.method == 'POST':
        form = EducationDetailsForm(request.POST, request.FILES, instance=education)
        if form.is_valid():
            education = form.save()
            messages.success(request, 'Education details saved successfully.')
            return redirect('registration_step_3', registration_id=registration_id)
    else:
        form = EducationDetailsForm(instance=education)
    
    context = {
        'form': form,
        'step': 2,
        'total_steps': 8,
        'step_title': 'Education Details',
        'student': student
    }
    return render(request, 'students/step_2.html', context)


def registration_step_3(request, registration_id):
    """Address Details Step"""
    student = get_object_or_404(Student, registration_id=registration_id)
    address = student.address
    
    if request.method == 'POST':
        form = AddressDetailsForm(request.POST, instance=address)
        if form.is_valid():
            address = form.save()
            messages.success(request, 'Address details saved successfully.')
            return redirect('registration_step_4', registration_id=registration_id)
    else:
        form = AddressDetailsForm(instance=address)
    
    context = {
        'form': form,
        'step': 3,
        'total_steps': 8,
        'step_title': 'Address Details',
        'student': student
    }
    return render(request, 'students/step_3.html', context)


def registration_step_4(request, registration_id):
    """Photo and Signature Upload Step"""
    student = get_object_or_404(Student, registration_id=registration_id)
    
    if request.method == 'POST':
        form = PhotoSignatureForm(request.POST, request.FILES, instance=student)
        if form.is_valid():
            # Validate photo
            if 'photo' in request.FILES:
                photo_validation = FaceDetection.validate_photo(request.FILES['photo'])
                if not photo_validation['valid']:
                    messages.error(request, photo_validation.get('message', 'Photo validation failed'))
                    return render(request, 'students/step_4.html', {'form': form, 'student': student})
            
            # Validate signature
            if 'signature' in request.FILES:
                signature_validation = SignatureValidation.validate_signature(request.FILES['signature'])
                if not signature_validation['valid']:
                    messages.error(request, signature_validation.get('message', 'Signature validation failed'))
                    return render(request, 'students/step_4.html', {'form': form, 'student': student})
            
            student = form.save()
            messages.success(request, 'Photo and signature uploaded successfully.')
            return redirect('registration_step_5', registration_id=registration_id)
    else:
        form = PhotoSignatureForm(instance=student)
    
    context = {
        'form': form,
        'step': 4,
        'total_steps': 8,
        'step_title': 'Photo & Signature',
        'student': student
    }
    return render(request, 'students/step_4.html', context)


def registration_step_5(request, registration_id):
    """Preview Step"""
    student = get_object_or_404(Student, registration_id=registration_id)
    
    context = {
        'student': student,
        'education': student.education,
        'address': student.address,
        'step': 5,
        'total_steps': 8,
        'step_title': 'Preview'
    }
    return render(request, 'students/step_5.html', context)


def registration_step_6(request, registration_id):
    """OTP Verification Step"""
    student = get_object_or_404(Student, registration_id=registration_id)
    
    if request.method == 'POST':
        action = request.POST.get('action')
        
        if action == 'send_email_otp':
            otp = OTPManager.generate_otp()
            otp_result = OTPManager.send_email_otp(student.email, otp)
            
            if otp_result['success']:
                OTPManager.store_otp(student.email, otp, 'email')
                messages.success(request, 'OTP sent to your email')
            else:
                messages.error(request, 'Failed to send email OTP')
            
            return render(request, 'students/step_6.html', {'student': student})
        
        elif action == 'send_phone_otp':
            otp = OTPManager.generate_otp()
            otp_result = OTPManager.send_sms_otp(student.phone, otp)
            
            if otp_result['success']:
                OTPManager.store_otp(student.phone, otp, 'phone')
                messages.success(request, 'OTP sent to your phone')
            else:
                messages.error(request, 'Failed to send phone OTP')
            
            return render(request, 'students/step_6.html', {'student': student})
        
        elif action == 'verify_email':
            email_otp = request.POST.get('email_otp')
            result = OTPManager.verify_otp(student.email, email_otp, 'email')
            
            if result['success']:
                student.email_verified = True
                student.save()
                messages.success(request, 'Email verified successfully')
            else:
                messages.error(request, result['error'])
            
            return render(request, 'students/step_6.html', {'student': student})
        
        elif action == 'verify_phone':
            phone_otp = request.POST.get('phone_otp')
            result = OTPManager.verify_otp(student.phone, phone_otp, 'phone')
            
            if result['success']:
                student.phone_verified = True
                student.save()
                messages.success(request, 'Phone verified successfully')
            else:
                messages.error(request, result['error'])
            
            return render(request, 'students/step_6.html', {'student': student})
        
        elif action == 'proceed':
            if student.email_verified and student.phone_verified:
                return redirect('registration_step_7', registration_id=registration_id)
            else:
                messages.error(request, 'Please verify both email and phone')
    
    context = {
        'student': student,
        'step': 6,
        'total_steps': 8,
        'step_title': 'OTP Verification'
    }
    return render(request, 'students/step_6.html', context)


def registration_step_7(request, registration_id):
    """Payment Step"""
    student = get_object_or_404(Student, registration_id=registration_id)
    payment_service = PaymentService()
    
    if request.method == 'POST':
        action = request.POST.get('action')
        
        if action == 'create_order':
            order_result = payment_service.initiate_registration_payment(student.id)
            
            if order_result['success']:
                return JsonResponse({
                    'success': True,
                    'order_id': order_result['order_id'],
                    'amount': order_result['amount'],
                    'key': settings.RAZORPAY_KEY_ID
                })
            else:
                return JsonResponse({
                    'success': False,
                    'error': order_result.get('error', 'Failed to create order')
                })
    
    context = {
        'student': student,
        'amount': payment_service.get_amount(),
        'step': 7,
        'total_steps': 8,
        'step_title': 'Payment',
        'razorpay_key': settings.RAZORPAY_KEY_ID
    }
    return render(request, 'students/step_7.html', context)


@csrf_exempt
def payment_callback(request):
    """Handle Razorpay payment callback"""
    if request.method == 'POST':
        data = json.loads(request.body)
        
        order_id = data.get('order_id')
        payment_id = data.get('payment_id')
        signature = data.get('signature')
        student_id = data.get('student_id')
        
        payment_service = PaymentService()
        result = payment_service.process_payment_callback(order_id, payment_id, signature)
        
        if result['success'] and result.get('verified'):
            student = get_object_or_404(Student, id=student_id)
            student.status = 'submitted'
            student.submitted_at = timezone.now()
            student.payment_id = payment_id
            student.amount_paid = PaymentService().get_amount()
            student.save()
            
            payment = student.payment
            payment.payment_id = payment_id
            payment.status = 'completed'
            payment.completed_at = timezone.now()
            payment.save()
            
            return JsonResponse({'success': True, 'registration_id': student.registration_id})
        else:
            return JsonResponse({'success': False, 'error': 'Payment verification failed'}, status=400)
    
    return JsonResponse({'success': False, 'error': 'Invalid request'}, status=400)


def registration_success(request, registration_id):
    """Registration Success Page"""
    student = get_object_or_404(Student, registration_id=registration_id)
    
    # Get related data
    education = Education.objects.filter(student=student).first()
    address = Address.objects.filter(student=student).first()
    
    # Generate and send certificate PDF
    try:
        # Generate certificate PDF
        pdf_buffer, password = CertificateService.generate_certificate_pdf(student)
        
        # Send email with PDF attachment
        if pdf_buffer:
            pdf_buffer.seek(0)
            email_result = EmailService.send_registration_certificate(
                student=student,
                education=education,
                address=address,
                pdf_file=pdf_buffer,
                password=password
            )
            
            if email_result['success']:
                messages.success(
                    request,
                    f"✓ Congratulations! Your certificate has been sent to {student.email}"
                )
                logger.info(f"Certificate sent successfully for {registration_id}")
            else:
                messages.warning(
                    request,
                    "Registration complete! Certificate email could not be sent. Please contact support."
                )
                logger.warning(f"Certificate email failed for {registration_id}: {email_result.get('error')}")
    except Exception as e:
        messages.warning(
            request,
            "Registration complete! There was an issue generating your certificate. Please contact support."
        )
        logger.error(f"Certificate generation failed for {registration_id}: {str(e)}")
    
    context = {
        'student': student,
        'education': education,
        'address': address,
        'step': 8,
        'total_steps': 8,
        'step_title': 'Registration Complete'
    }
    return render(request, 'students/step_8.html', context)


@require_POST
def validate_aadhar(request):
    """Validate Aadhar number and document"""
    aadhar_number = request.POST.get('aadhar_number')
    
    if Student.objects.filter(aadhar_number=aadhar_number).exists():
        return JsonResponse({'valid': False, 'message': 'This Aadhar number is already registered'})
    
    return JsonResponse({'valid': True, 'message': 'Aadhar number is valid'})


@require_POST
def validate_pan(request):
    """Validate PAN number"""
    pan_number = request.POST.get('pan_number')
    
    if Student.objects.filter(pan_number=pan_number).exists():
        return JsonResponse({'valid': False, 'message': 'This PAN number is already registered'})
    
    return JsonResponse({'valid': True, 'message': 'PAN number is valid'})


def upload_progress(request):
    """Check file upload progress"""
    progress_id = request.GET.get('progress_id')
    
    if progress_id:
        progress = cache.get(f'upload_progress_{progress_id}')
        return JsonResponse({'progress': progress or 0})
    
    return JsonResponse({'progress': 0})


# Import settings at the top
from django.conf import settings
