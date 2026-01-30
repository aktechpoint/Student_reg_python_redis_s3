from django.urls import path
from . import views

urlpatterns = [
    path('step-1/', views.registration_step_1, name='registration_step_1'),
    path('step-2/<str:registration_id>/', views.registration_step_2, name='registration_step_2'),
    path('step-3/<str:registration_id>/', views.registration_step_3, name='registration_step_3'),
    path('step-4/<str:registration_id>/', views.registration_step_4, name='registration_step_4'),
    path('step-5/<str:registration_id>/', views.registration_step_5, name='registration_step_5'),
    path('step-6/<str:registration_id>/', views.registration_step_6, name='registration_step_6'),
    path('step-7/<str:registration_id>/', views.registration_step_7, name='registration_step_7'),
    path('success/<str:registration_id>/', views.registration_success, name='registration_success'),
    path('payment-callback/', views.payment_callback, name='payment_callback'),
    path('validate-aadhar/', views.validate_aadhar, name='validate_aadhar'),
    path('validate-pan/', views.validate_pan, name='validate_pan'),
    path('upload-progress/', views.upload_progress, name='upload_progress'),
]
