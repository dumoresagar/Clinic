# forms.py
from django import forms
from django.contrib.auth.forms import AuthenticationForm
from .models import User, sent_otp
import random

class UserRegistrationForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    confirm_password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = [
            'email', 'password', 'confirm_password', 'role',
            'phone_number', 'first_name', 'last_name', 'gender',
            'address', 'age', 'user_image'
        ]

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")

        if password != confirm_password:
            raise forms.ValidationError("Passwords do not match")
        
        if User.objects.filter(phone_number=cleaned_data.get('phone_number')).exists():
            raise forms.ValidationError("Phone number already registered")

        return cleaned_data

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data["password"])
        if commit:
            user.save()
            # Create OTP entry
            otp = random.randint(100000, 999999)
            sent_otp.objects.create(user=user, otp=otp)
        return user

class EmailAuthenticationForm(AuthenticationForm):
    username = forms.EmailField(label='Email Address')