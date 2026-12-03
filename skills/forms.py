
from django import forms
from .models import StudentSkill


class StudentSkillForm(forms.ModelForm):

    class Meta:
        model = StudentSkill

        fields = [
            'skill',
            'level',
            'years_of_experience',
        ]

        widgets = {
            'skill': forms.Select(attrs={
                'class': 'form-select'
            }),

            'level': forms.Select(attrs={
                'class': 'form-select'
            }),

            'years_of_experience': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Example: 1.5',
                'step': '0.1',
                'min': '0'
            }),
        }
