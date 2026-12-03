
from django import forms
from .models import JobApplication


class JobApplicationForm(forms.ModelForm):

    class Meta:
        model = JobApplication
        fields = ['cover_letter', 'resume']

        widgets = {
            'cover_letter': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5,
                'placeholder': 'Why are you interested in this job?'
            }),
            'resume': forms.ClearableFileInput(attrs={
                'class': 'form-control'
            }),
        }


class ApplicationStatusForm(forms.ModelForm):

    class Meta:
        model = JobApplication
        fields = ['status']

        widgets = {
            'status': forms.Select(attrs={
                'class': 'form-select'
            }),
        }
