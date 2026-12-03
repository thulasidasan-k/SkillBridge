
from django import forms
from .models import RecruiterProfile


class RecruiterProfileForm(forms.ModelForm):

    class Meta:
        model = RecruiterProfile

        fields = [
            'company_name',
            'designation',
            'company_website',
            'company_description',
            'company_location',
            'company_logo',
        ]

        widgets = {
            'company_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter company name'
            }),

            'designation': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Your designation'
            }),

            'company_website': forms.URLInput(attrs={
                'class': 'form-control',
                'placeholder': 'https://example.com'
            }),

            'company_description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Tell us about your company'
            }),

            'company_location': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Company location'
            }),

            'company_logo': forms.ClearableFileInput(attrs={
                'class': 'form-control'
            }),
        }
