from django import forms
from django.core.exceptions import ValidationError
from .models import Student, Education, Address
import re


class BasicDetailsForm(forms.ModelForm):
    phone = forms.CharField(
        max_length=20,
        widget=forms.TextInput(attrs={
            'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500',
            'placeholder': 'Enter phone number'
        })
    )
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500',
            'placeholder': 'Enter email address'
        })
    )

    class Meta:
        model = Student
        fields = ['first_name', 'last_name', 'date_of_birth', 'gender', 'nationality', 'email', 'phone', 'aadhar_number', 'pan_number']
        widgets = {
            'first_name': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500',
                'placeholder': 'Enter first name'
            }),
            'last_name': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500',
                'placeholder': 'Enter last name'
            }),
            'date_of_birth': forms.DateInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500',
                'type': 'date'
            }),
            'gender': forms.Select(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500'
            }),
            'nationality': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500',
                'placeholder': 'Enter nationality'
            }),
            'aadhar_number': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500',
                'placeholder': 'Enter Aadhar number'
            }),
            'pan_number': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500',
                'placeholder': 'Enter PAN number'
            }),
        }

    def clean_phone(self):
        phone = self.cleaned_data.get('phone')
        if not re.match(r'^[0-9]{10,}$', phone.replace(' ', '').replace('-', '')):
            raise ValidationError('Phone number must contain at least 10 digits.')
        return phone

    def clean_aadhar_number(self):
        aadhar = self.cleaned_data.get('aadhar_number')
        if aadhar and not re.match(r'^[0-9]{12}$', aadhar.replace(' ', '').replace('-', '')):
            raise ValidationError('Aadhar number must be 12 digits.')
        return aadhar

    def clean_pan_number(self):
        pan = self.cleaned_data.get('pan_number')
        if pan and not re.match(r'^[A-Z]{5}[0-9]{4}[A-Z]{1}$', pan.upper()):
            raise ValidationError('Invalid PAN number format.')
        return pan


class EducationDetailsForm(forms.ModelForm):
    class Meta:
        model = Education
        fields = [
            'class_10_board', 'class_10_year', 'class_10_percentage', 'class_10_certificate', 'class_10_marksheet',
            'class_12_board', 'class_12_year', 'class_12_percentage', 'class_12_certificate', 'class_12_marksheet',
            'graduation_university', 'graduation_degree', 'graduation_field', 'graduation_year', 'graduation_cgpa',
            'graduation_certificate', 'graduation_marksheet',
            'post_graduation_university', 'post_graduation_degree', 'post_graduation_field', 'post_graduation_year',
            'post_graduation_cgpa', 'post_graduation_certificate', 'post_graduation_marksheet',
        ]
        widgets = {
            'class_10_board': forms.TextInput(attrs={'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg'}),
            'class_10_year': forms.NumberInput(attrs={'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg', 'type': 'number'}),
            'class_10_percentage': forms.NumberInput(attrs={'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg', 'step': '0.01'}),
            'class_10_certificate': forms.FileInput(attrs={'class': 'w-full', 'accept': '.pdf,.jpg,.jpeg,.png'}),
            'class_10_marksheet': forms.FileInput(attrs={'class': 'w-full', 'accept': '.pdf,.jpg,.jpeg,.png'}),
            
            'class_12_board': forms.TextInput(attrs={'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg'}),
            'class_12_year': forms.NumberInput(attrs={'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg', 'type': 'number'}),
            'class_12_percentage': forms.NumberInput(attrs={'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg', 'step': '0.01'}),
            'class_12_certificate': forms.FileInput(attrs={'class': 'w-full', 'accept': '.pdf,.jpg,.jpeg,.png'}),
            'class_12_marksheet': forms.FileInput(attrs={'class': 'w-full', 'accept': '.pdf,.jpg,.jpeg,.png'}),
            
            'graduation_university': forms.TextInput(attrs={'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg'}),
            'graduation_degree': forms.TextInput(attrs={'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg'}),
            'graduation_field': forms.TextInput(attrs={'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg'}),
            'graduation_year': forms.NumberInput(attrs={'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg', 'type': 'number'}),
            'graduation_cgpa': forms.NumberInput(attrs={'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg', 'step': '0.01'}),
            'graduation_certificate': forms.FileInput(attrs={'class': 'w-full', 'accept': '.pdf,.jpg,.jpeg,.png'}),
            'graduation_marksheet': forms.FileInput(attrs={'class': 'w-full', 'accept': '.pdf,.jpg,.jpeg,.png'}),
            
            'post_graduation_university': forms.TextInput(attrs={'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg'}),
            'post_graduation_degree': forms.TextInput(attrs={'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg'}),
            'post_graduation_field': forms.TextInput(attrs={'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg'}),
            'post_graduation_year': forms.NumberInput(attrs={'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg', 'type': 'number'}),
            'post_graduation_cgpa': forms.NumberInput(attrs={'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg', 'step': '0.01'}),
            'post_graduation_certificate': forms.FileInput(attrs={'class': 'w-full', 'accept': '.pdf,.jpg,.jpeg,.png'}),
            'post_graduation_marksheet': forms.FileInput(attrs={'class': 'w-full', 'accept': '.pdf,.jpg,.jpeg,.png'}),
        }


class AddressDetailsForm(forms.ModelForm):
    class Meta:
        model = Address
        fields = [
            'permanent_address_line1', 'permanent_address_line2', 'permanent_city', 'permanent_state',
            'permanent_postal_code', 'permanent_country', 'same_as_permanent',
            'current_address_line1', 'current_address_line2', 'current_city', 'current_state',
            'current_postal_code', 'current_country'
        ]
        widgets = {
            'permanent_address_line1': forms.TextInput(attrs={'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg'}),
            'permanent_address_line2': forms.TextInput(attrs={'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg'}),
            'permanent_city': forms.TextInput(attrs={'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg'}),
            'permanent_state': forms.TextInput(attrs={'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg'}),
            'permanent_postal_code': forms.TextInput(attrs={'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg'}),
            'permanent_country': forms.TextInput(attrs={'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg'}),
            'same_as_permanent': forms.CheckboxInput(attrs={'class': 'h-4 w-4 cursor-pointer'}),
            'current_address_line1': forms.TextInput(attrs={'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg'}),
            'current_address_line2': forms.TextInput(attrs={'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg'}),
            'current_city': forms.TextInput(attrs={'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg'}),
            'current_state': forms.TextInput(attrs={'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg'}),
            'current_postal_code': forms.TextInput(attrs={'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg'}),
            'current_country': forms.TextInput(attrs={'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg'}),
        }


class PhotoSignatureForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['photo', 'signature']
        widgets = {
            'photo': forms.FileInput(attrs={'class': 'w-full', 'accept': 'image/*', 'capture': 'environment'}),
            'signature': forms.FileInput(attrs={'class': 'w-full', 'accept': 'image/*'}),
        }
