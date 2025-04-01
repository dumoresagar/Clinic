# views.py
from django.shortcuts import render
from .forms import CreateAppointmentModelForm
from django.shortcuts import render, redirect


def home(request):
    return render(request, 'index.html')

def about(request):
    return render(request, 'about.html')

def service(request):
    return render(request, 'service.html')

def price(request):
    return render(request, 'price.html')

def team(request):
    return render(request, 'team.html')

def testimonial(request):
    return render(request, 'testimonial.html')

def appointment(request):
    return render(request, 'appointment.html')

def contact(request):
    return render(request, 'contact.html')

def appointment_success(request):
    return render(request, 'appointment_success.html')

def Createappointment(request):
    form = CreateAppointmentModelForm()
    if request.method == 'POST':
        form = CreateAppointmentModelForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/appointment-success')
    template_name = 'create_appointment.html'
    context = {'form': form}
    return render(request, template_name, context)