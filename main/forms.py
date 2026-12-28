
from django import forms
from .models import Enquiry


class EnquiryForm(forms.ModelForm):

    class Meta:
        model = Enquiry
        fields = [
            "name",
            "company",
            "email",
            "phone",
            "service",
            "origin",
            "destination",
            "cargo",
            "required_date",
            "details",
        ]

        widgets = {
            "name": forms.TextInput(attrs={
                "placeholder": "Your full name"
            }),
            "company": forms.TextInput(attrs={
                "placeholder": "Company name"
            }),
            "email": forms.EmailInput(attrs={
                "placeholder": "Email address"
            }),
            "phone": forms.TextInput(attrs={
                "placeholder": "Phone / WhatsApp"
            }),
            "service": forms.Select(),
            "origin": forms.TextInput(attrs={
                "placeholder": "Origin / city"
            }),
            "destination": forms.TextInput(attrs={
                "placeholder": "Destination / city"
            }),
            "cargo": forms.TextInput(attrs={
                "placeholder": "Cargo type & weight"
            }),
            "required_date": forms.DateInput(attrs={
                "type": "date"
            }),
            "details": forms.Textarea(attrs={
                "placeholder": "Dimensions, quantity, special requirements",
                "rows": 4
            }),
        }
