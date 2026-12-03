
from django import forms
from .models import Job


class JobForm(forms.ModelForm):

    class Meta:
        model = Job

        fields = [
            'title',
            'company_name',
            'description',
            'responsibilities',
            'qualifications',
            'job_type',
            'experience_level',
            'location',
            'salary_min',
            'salary_max',
            'required_skills',
            'application_deadline',
            'status',
        ]

        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Example: Python Developer'
            }),

            'company_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Company name'
            }),

            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Describe the job role'
            }),

            'responsibilities': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Job responsibilities'
            }),

            'qualifications': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Required qualifications'
            }),

            'job_type': forms.Select(attrs={
                'class': 'form-select'
            }),

            'experience_level': forms.Select(attrs={
                'class': 'form-select'
            }),

            'location': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Example: Bengaluru'
            }),

            'salary_min': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Minimum salary',
                'step': '0.01'
            }),

            'salary_max': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Maximum salary',
                'step': '0.01'
            }),

            'required_skills': forms.SelectMultiple(attrs={
                'class': 'form-select',
                'size': 5
            }),

            'application_deadline': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),

            'status': forms.Select(attrs={
                'class': 'form-select'
            }),
        }
