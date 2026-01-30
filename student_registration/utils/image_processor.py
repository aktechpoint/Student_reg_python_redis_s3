import cv2
import numpy as np
from PIL import Image
import io
import pytesseract
from django.conf import settings
from django.core.files.base import ContentFile
import logging

logger = logging.getLogger(__name__)


class ImageValidator:
    """Validate and process images for registration"""
    
    ALLOWED_FORMATS = ['jpg', 'jpeg', 'png', 'gif', 'bmp']
    MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB
    MIN_WIDTH = 100
    MIN_HEIGHT = 100
    MAX_WIDTH = 5000
    MAX_HEIGHT = 5000

    @staticmethod
    def validate_image(file):
        """Validate image file"""
        errors = []
        
        # Check file size
        if file.size > ImageValidator.MAX_FILE_SIZE:
            errors.append(f'File size exceeds {ImageValidator.MAX_FILE_SIZE / (1024*1024):.0f}MB limit')
        
        # Check file format
        if not ImageValidator._check_format(file):
            errors.append('Invalid image format. Allowed: ' + ', '.join(ImageValidator.ALLOWED_FORMATS))
        
        # Check image dimensions
        try:
            img = Image.open(file)
            width, height = img.size
            
            if width < ImageValidator.MIN_WIDTH or height < ImageValidator.MIN_HEIGHT:
                errors.append(f'Image too small. Minimum: {ImageValidator.MIN_WIDTH}x{ImageValidator.MIN_HEIGHT}')
            
            if width > ImageValidator.MAX_WIDTH or height > ImageValidator.MAX_HEIGHT:
                errors.append(f'Image too large. Maximum: {ImageValidator.MAX_WIDTH}x{ImageValidator.MAX_HEIGHT}')
        except Exception as e:
            errors.append(f'Invalid image file: {str(e)}')
        
        return {
            'valid': len(errors) == 0,
            'errors': errors
        }

    @staticmethod
    def _check_format(file):
        """Check if file format is allowed"""
        if hasattr(file, 'content_type'):
            return any(fmt in file.content_type.lower() for fmt in ImageValidator.ALLOWED_FORMATS)
        
        # Fallback to extension check
        name = file.name.lower()
        return any(name.endswith(f'.{fmt}') for fmt in ImageValidator.ALLOWED_FORMATS)

    @staticmethod
    def enhance_image_quality(file):
        """Enhance image quality for better OCR"""
        try:
            img = Image.open(file)
            img = img.convert('RGB')
            
            # Resize if needed
            img.thumbnail((3000, 3000), Image.Resampling.LANCZOS)
            
            # Convert to numpy array for processing
            img_array = np.array(img)
            
            # Apply CLAHE (Contrast Limited Adaptive Histogram Equalization)
            gray = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)
            clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
            enhanced = clahe.apply(gray)
            
            # Convert back to RGB
            enhanced_rgb = cv2.cvtColor(enhanced, cv2.COLOR_GRAY2RGB)
            enhanced_img = Image.fromarray(enhanced_rgb)
            
            # Save to bytes
            img_bytes = io.BytesIO()
            enhanced_img.save(img_bytes, format='PNG')
            img_bytes.seek(0)
            
            return {
                'success': True,
                'image': img_bytes,
                'image_obj': enhanced_img
            }
        except Exception as e:
            logger.error(f'Image enhancement failed: {str(e)}')
            return {
                'success': False,
                'error': str(e)
            }


class DocumentOCR:
    """Extract text from document images using OCR"""

    @staticmethod
    def extract_text(file):
        """Extract text from image using Tesseract OCR"""
        try:
            img = Image.open(file)
            
            # Enhance image for better OCR
            enhancement = ImageValidator.enhance_image_quality(file)
            if enhancement['success']:
                img = enhancement['image_obj']
            
            # Extract text
            text = pytesseract.image_to_string(img, lang='eng+hin')
            
            return {
                'success': True,
                'text': text,
                'confidence': 'moderate'  # Tesseract doesn't provide confidence directly
            }
        except Exception as e:
            logger.error(f'OCR failed: {str(e)}')
            return {
                'success': False,
                'error': str(e)
            }

    @staticmethod
    def validate_aadhar_document(file):
        """Validate if document appears to be an Aadhar card"""
        try:
            text = DocumentOCR.extract_text(file)
            if not text['success']:
                return {'success': False, 'error': 'Could not process image'}
            
            extracted_text = text['text'].lower()
            
            # Check for Aadhar-specific keywords
            aadhar_keywords = ['aadhar', 'aadhaar', 'unique identification', 'uid', 'registrar']
            is_aadhar = any(keyword in extracted_text for keyword in aadhar_keywords)
            
            return {
                'success': True,
                'is_aadhar': is_aadhar,
                'extracted_text': text['text'],
                'confidence': 'moderate'
            }
        except Exception as e:
            return {'success': False, 'error': str(e)}

    @staticmethod
    def validate_pan_document(file):
        """Validate if document appears to be a PAN card"""
        try:
            text = DocumentOCR.extract_text(file)
            if not text['success']:
                return {'success': False, 'error': 'Could not process image'}
            
            extracted_text = text['text'].lower()
            
            # Check for PAN-specific keywords
            pan_keywords = ['pan', 'permanent account number', 'income tax']
            is_pan = any(keyword in extracted_text for keyword in pan_keywords)
            
            return {
                'success': True,
                'is_pan': is_pan,
                'extracted_text': text['text'],
                'confidence': 'moderate'
            }
        except Exception as e:
            return {'success': False, 'error': str(e)}


class FaceDetection:
    """Detect faces in images for photo validation"""

    CASCADE_PATH = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
    
    @staticmethod
    def detect_faces(file):
        """Detect faces in image"""
        try:
            # Load cascade classifier
            face_cascade = cv2.CascadeClassifier(FaceDetection.CASCADE_PATH)
            
            # Read image
            img = Image.open(file)
            img_array = np.array(img)
            
            # Convert to grayscale for face detection
            if len(img_array.shape) == 3:
                gray = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)
            else:
                gray = img_array
            
            # Detect faces
            faces = face_cascade.detectMultiScale(
                gray,
                scaleFactor=1.3,
                minNeighbors=4,
                minSize=(30, 30)
            )
            
            face_count = len(faces)
            
            return {
                'success': True,
                'face_count': face_count,
                'faces_detected': face_count > 0,
                'faces': faces.tolist() if face_count > 0 else []
            }
        except Exception as e:
            logger.error(f'Face detection failed: {str(e)}')
            return {
                'success': False,
                'error': str(e)
            }

    @staticmethod
    def validate_photo(file):
        """Validate photo for registration (should have exactly one face)"""
        validation = ImageValidator.validate_image(file)
        if not validation['valid']:
            return {
                'success': False,
                'valid': False,
                'errors': validation['errors']
            }
        
        face_detection = FaceDetection.detect_faces(file)
        
        if not face_detection['success']:
            return {
                'success': False,
                'valid': False,
                'error': face_detection.get('error', 'Face detection failed')
            }
        
        face_count = face_detection['face_count']
        
        if face_count == 0:
            return {
                'success': True,
                'valid': False,
                'message': 'No face detected in the image. Please upload a clear photo with your face visible.'
            }
        elif face_count > 1:
            return {
                'success': True,
                'valid': False,
                'message': f'Multiple faces detected ({face_count}). Please upload a photo with only your face.'
            }
        else:
            return {
                'success': True,
                'valid': True,
                'message': 'Photo is valid. One face detected.'
            }


class SignatureValidation:
    """Validate signature images"""

    @staticmethod
    def validate_signature(file):
        """Validate signature image"""
        validation = ImageValidator.validate_image(file)
        if not validation['valid']:
            return {
                'success': False,
                'valid': False,
                'errors': validation['errors']
            }
        
        try:
            img = Image.open(file)
            img_array = np.array(img.convert('L'))  # Convert to grayscale
            
            # Check if image has enough non-white pixels (signature content)
            white_pixels = np.sum(img_array > 240)
            total_pixels = img_array.size
            white_ratio = white_pixels / total_pixels
            
            # If more than 90% white, it's likely blank
            if white_ratio > 0.9:
                return {
                    'success': True,
                    'valid': False,
                    'message': 'Signature image appears to be blank. Please provide a clear signature.'
                }
            
            return {
                'success': True,
                'valid': True,
                'message': 'Signature is valid.'
            }
        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }
