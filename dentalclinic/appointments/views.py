from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import AppointmentForm
from django.views import View






class AddAppointmentView(View):
    def get(self,request):
        form = AppointmentForm()
        template_name = 'landingpage/appointment.html'
        context = {'form':form}
        return render(request, template_name, context)
    def post(self,request):
        form = AppointmentForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return redirect("/")
        template_name = 'landingpage/appointment.html'
        context = {'form': form}
        return render(request, template_name, context)