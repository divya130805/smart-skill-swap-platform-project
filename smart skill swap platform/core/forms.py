from django import forms
from django.contrib.auth.models import User

class RegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control form-control-lg bg-light', 'placeholder': '******'}))
    confirm_password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control form-control-lg bg-light', 'placeholder': '******'}))

    class Meta:
        model = User
        fields = ['username', 'email', 'password']
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control form-control-lg bg-light', 'placeholder': 'John Doe'}),
            'email': forms.EmailInput(attrs={'class': 'form-control form-control-lg bg-light', 'placeholder': 'name@example.com'}),
        }

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")

        if password != confirm_password:
            raise forms.ValidationError("Passwords do not match")

from .models import Skill, Session

class SkillForm(forms.ModelForm):
    class Meta:
        model = Skill
        fields = ['name', 'description', 'level']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Python Programming'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Describe your expertise...'}),
            'level': forms.Select(attrs={'class': 'form-select'}),
        }

class SessionBookingForm(forms.ModelForm):
    class Meta:
        model = Session
        fields = ['scheduled_time']
        widgets = {
            'scheduled_time': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
        }

class RateSessionForm(forms.ModelForm):
    class Meta:
        model = Session
        fields = ['rating', 'feedback']
        widgets = {
            'rating': forms.HiddenInput(),
            'feedback': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Share your learning experience...'}),
        }
