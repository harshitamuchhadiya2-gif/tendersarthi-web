from django import forms
from .models import Enquiry

class EnquiryForm(forms.ModelForm):
    class Meta:
        model = Enquiry
        fields = ['full_name', 'company_name', 'email', 'phone', 'service', 'message']
        widgets = {
            'full_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. Ramesh Patel',
                'required': True,
                'id': 'form-fullname'
            }),
            'company_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. Patel Engineering Works',
                'id': 'form-company'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'name@company.com',
                'required': True,
                'id': 'form-email'
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '10-digit mobile number',
                'required': True,
                'id': 'form-phone'
            }),
            'service': forms.Select(attrs={
                'class': 'form-control select-control',
                'required': True,
                'id': 'form-service'
            }, choices=[
                ('', 'Select a service category'),
                ('Tender Participation Consultancy', 'Tender Participation Consultancy'),
                ('GeM Registration & Portal Advisory', 'GeM Registration & Portal Advisory'),
                ('Udyam (MSME) Registration', 'Udyam (MSME) Registration'),
                ('Business Registrations & Empanelment', 'Business Registrations & Empanelment'),
                ('Tender Documentation & Compliance', 'Tender Documentation & Compliance'),
                ('Bid Preparation & Commercial Advisory', 'Bid Preparation & Commercial Advisory'),
                ('General Consultation', 'General Tender Enquiry'),
            ]),
            'message': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Mention tender ID, product category, or specific requirements you need help with...',
                'id': 'form-message'
            }),
        }
