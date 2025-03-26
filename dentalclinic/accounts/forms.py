# forms.py
from django import forms
from django.contrib.auth.forms import AuthenticationForm
from .models import User, sent_otp
import random
from django.contrib.auth.forms import UserCreationForm, UserChangeForm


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



class UserRegistrationForm(UserCreationForm):
    password1 = forms.CharField(
        label="Password",
        widget=forms.PasswordInput(attrs={'class': 'form-control'}),
    )
    password2 = forms.CharField(
        label="Confirm Password",
        widget=forms.PasswordInput(attrs={'class': 'form-control'}),
    )

    class Meta:
        model = User
        fields = ('email', 'role', 'phone_number', 'password1', 'password2')
        widgets = {
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'role': forms.Select(attrs={'class': 'form-control'}),
            'phone_number': forms.TextInput(attrs={'class': 'form-control'}),
        }

class UserProfileForm(UserChangeForm):
    password = None  # Remove password field

    class Meta:
        model = User
        fields = ('first_name', 'last_name', 'gender', 'address', 
                 'phone_number', 'age', 'user_image')
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'gender': forms.Select(attrs={'class': 'form-control'}),
            'address': forms.TextInput(attrs={'class': 'form-control'}),
            'phone_number': forms.TextInput(attrs={'class': 'form-control'}),
            'age': forms.NumberInput(attrs={'class': 'form-control'}),
        }
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['gender'].widget.attrs.update({'class': 'form-select'})
        self.fields['gender'].required = False  # If you want it to be optional