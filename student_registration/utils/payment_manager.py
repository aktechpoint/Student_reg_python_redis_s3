import razorpay
from django.conf import settings
import logging

logger = logging.getLogger(__name__)


class PaymentManager:
    """Handle payment processing with Razorpay"""
    
    REGISTRATION_FEE = 500  # Amount in INR

    def __init__(self):
        if not settings.RAZORPAY_KEY_ID or not settings.RAZORPAY_KEY_SECRET:
            logger.warning('Razorpay credentials not configured')
            self.client = None
        else:
            self.client = razorpay.Client(
                auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET)
            )

    def create_order(self, student_id, amount=None):
        """Create a payment order"""
        if not self.client:
            return {'success': False, 'error': 'Payment service not configured'}
        
        if amount is None:
            amount = self.REGISTRATION_FEE
        
        try:
            # Amount is in smallest currency unit (paise for INR)
            amount_in_paise = int(amount * 100)
            
            order_data = {
                'amount': amount_in_paise,
                'currency': 'INR',
                'notes': {
                    'student_id': str(student_id)
                }
            }
            
            order = self.client.order.create(data=order_data)
            
            return {
                'success': True,
                'order_id': order['id'],
                'amount': amount,
                'currency': 'INR'
            }
        except Exception as e:
            logger.error(f'Order creation failed: {str(e)}')
            return {'success': False, 'error': str(e)}

    def verify_payment(self, order_id, payment_id, signature):
        """Verify payment signature"""
        if not self.client:
            return {'success': False, 'error': 'Payment service not configured'}
        
        try:
            verify_data = {
                'razorpay_order_id': order_id,
                'razorpay_payment_id': payment_id,
                'razorpay_signature': signature
            }
            
            result = self.client.utility.verify_payment_signature(verify_data)
            
            return {
                'success': True,
                'verified': True,
                'payment_id': payment_id,
                'order_id': order_id
            }
        except razorpay.BadRequestError:
            logger.error('Payment verification failed: Invalid signature')
            return {
                'success': True,
                'verified': False,
                'error': 'Invalid payment signature'
            }
        except Exception as e:
            logger.error(f'Payment verification error: {str(e)}')
            return {'success': False, 'error': str(e)}

    def get_payment_details(self, payment_id):
        """Get payment details from Razorpay"""
        if not self.client:
            return {'success': False, 'error': 'Payment service not configured'}
        
        try:
            payment = self.client.payment.fetch(payment_id)
            
            return {
                'success': True,
                'payment_id': payment['id'],
                'amount': payment['amount'] / 100,  # Convert from paise to INR
                'currency': payment['currency'],
                'status': payment['status'],
                'method': payment.get('method'),
                'created_at': payment.get('created_at')
            }
        except Exception as e:
            logger.error(f'Failed to fetch payment details: {str(e)}')
            return {'success': False, 'error': str(e)}


class PaymentService:
    """High-level payment service"""
    
    def __init__(self):
        self.manager = PaymentManager()

    def initiate_registration_payment(self, student_id, amount=None):
        """Initiate registration payment"""
        return self.manager.create_order(student_id, amount)

    def process_payment_callback(self, order_id, payment_id, signature):
        """Process payment callback from Razorpay"""
        return self.manager.verify_payment(order_id, payment_id, signature)

    def get_amount(self):
        """Get registration fee amount"""
        return PaymentManager.REGISTRATION_FEE
