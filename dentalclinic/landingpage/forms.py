
from django import forms
from appointments.models import Appointment,Doctor, Service

    


class CreateAppointmentModelForm(forms.ModelForm):
    appointment_date = forms.DateTimeField(
        widget=forms.DateTimeInput(attrs={'type': 'datetime-local', 'class': 'form-control bg-light border-0'}),
        required=True
    )

    class Meta:
        model = Appointment
        fields = ['full_name', 'age', 'address', 'mobile_number', 'doctor_id', 'service_id', 'appointment_date']
        widgets = {
            'full_name': forms.TextInput(attrs={'class': 'form-control bg-light border-0', 'placeholder': 'Your Name'}),
            'age': forms.NumberInput(attrs={'class': 'form-control bg-light border-0', 'placeholder': 'Age'}),
            'address': forms.TextInput(attrs={'class': 'form-control bg-light border-0', 'placeholder': 'Address'}),
            'mobile_number': forms.TextInput(attrs={'class': 'form-control bg-light border-0', 'placeholder': 'Mobile Number'}),
            'doctor_id': forms.Select(attrs={'class': 'form-select bg-light border-0'}),
            'service_id': forms.Select(attrs={'class': 'form-select bg-light border-0'}),
        }

    def __init__(self, *args, **kwargs):
        super(CreateAppointmentModelForm, self).__init__(*args, **kwargs)
        self.fields['doctor_id'].queryset = Doctor.objects.all()
        self.fields['service_id'].queryset = Service.objects.all()

