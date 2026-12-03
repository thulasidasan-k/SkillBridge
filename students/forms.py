
from django import forms
from .models import StudentProfile


class StudentProfileForm(forms.ModelForm):

    class Meta:
        model = StudentProfile

        fields = [
            'headline',
            'bio',
            'phone',
            'location',
            'university',
            'degree',
            'graduation_year',
            'github_url',
            'linkedin_url',
            'resume',
            'profile_picture',
        ]

        widgets = {
            'headline': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Example: Python Full Stack Developer'
            }),

            'bio': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Tell us about yourself'
            }),

            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter phone number'
            }),

            'location': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Your city'
            }),

            'university': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'University name'
            }),

            'degree': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Example: B.Sc Computer Science'
            }),

            'graduation_year': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '2027'
            }),

            'github_url': forms.URLInput(attrs={
                'class': 'form-control',
                'placeholder': 'https://github.com/username'
            }),

            'linkedin_url': forms.URLInput(attrs={
                'class': 'form-control',
                'placeholder': 'https://linkedin.com/in/username'
            }),

            'resume': forms.ClearableFileInput(attrs={
                'class': 'form-control'
            }),

            'profile_picture': forms.ClearableFileInput(attrs={
                'class': 'form-control'
            }),
        }
