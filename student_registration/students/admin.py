from django.contrib import admin
from .models import Student, Education, Address, OTPVerification, Payment


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('registration_id', 'first_name', 'last_name', 'email', 'status', 'created_at')
    list_filter = ('status', 'created_at', 'email_verified', 'phone_verified')
    search_fields = ('registration_id', 'email', 'first_name', 'last_name', 'aadhar_number', 'pan_number')
    readonly_fields = ('registration_id', 'created_at', 'updated_at', 'submitted_at')
    
    fieldsets = (
        ('Registration Details', {
            'fields': ('registration_id', 'status', 'created_at', 'updated_at', 'submitted_at')
        }),
        ('Personal Information', {
            'fields': ('first_name', 'last_name', 'date_of_birth', 'gender', 'nationality')
        }),
        ('Contact Information', {
            'fields': ('email', 'phone', 'email_verified', 'phone_verified')
        }),
        ('Government IDs', {
            'fields': ('aadhar_number', 'pan_number')
        }),
        ('Address', {
            'fields': ('address_line1', 'address_line2', 'city', 'state', 'postal_code', 'country')
        }),
        ('Documents', {
            'fields': ('photo', 'signature')
        }),
        ('Payment Information', {
            'fields': ('payment_id', 'amount_paid')
        }),
    )


@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ('student', 'class_12_year', 'graduation_year', 'post_graduation_year')
    search_fields = ('student__first_name', 'student__last_name', 'student__registration_id')
    readonly_fields = ('created_at', 'updated_at')


@admin.register(Address)
class AddressAdmin(admin.ModelAdmin):
    list_display = ('student', 'permanent_city', 'permanent_state', 'same_as_permanent')
    search_fields = ('student__first_name', 'student__last_name', 'permanent_city')
    readonly_fields = ('created_at', 'updated_at')


@admin.register(OTPVerification)
class OTPVerificationAdmin(admin.ModelAdmin):
    list_display = ('student', 'phone_verified_at', 'email_verified_at')
    search_fields = ('student__registration_id', 'student__email')
    readonly_fields = ('phone_otp_created', 'email_otp_created', 'phone_verified_at', 'email_verified_at')


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('student', 'amount', 'status', 'created_at', 'completed_at')
    list_filter = ('status', 'created_at', 'payment_gateway')
    search_fields = ('payment_id', 'student__registration_id', 'student__email')
    readonly_fields = ('created_at', 'completed_at')
