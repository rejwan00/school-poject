from django import forms
from .models import User
class RegisterForm(forms.ModelForm):
    password=forms.CharField(widget=forms.PasswordInput())
    confirm_password=forms.CharField(widget=forms.PasswordInput())
    class Meta:
        model=User; fields=('username','email','role','password')
    def clean(self):
        cleaned=super().clean()
        if cleaned.get('password')!=cleaned.get('confirm_password'):
            raise forms.ValidationError('Passwords do not match')
        return cleaned
