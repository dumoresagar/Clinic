from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import AppointmentForm
from django.views import View
from .models import Appointment,Doctor
from django.http import JsonResponse

from django.shortcuts import render, get_object_or_404, redirect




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
    
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import render
from django.views import View
from .models import Appointment

class AppointmentListView(View):
    def get(self, request):
        # Get filter parameters
        filters = {
            'patient_name': request.GET.get('patient_name', '').strip(),
            'address': request.GET.get('address', '').strip(),
            'age': request.GET.get('age', '').strip(),
            'mobile_number': request.GET.get('mobile_number', '').strip(),
            'doctor_id': request.GET.get('doctor_id', '').strip(),
            'service_id': request.GET.get('service_id', '').strip(),
            'appointment_date': request.GET.get('appointment_date', '').strip(),
            'status': request.GET.get('status', '').strip(),

        }

        # Start with all appointments
        appointments = Appointment.objects.all()

        # Apply filters
        if filters['patient_name']:
            appointments = appointments.filter(full_name__icontains=filters['patient_name'])
        if filters['address']:
            appointments = appointments.filter(address__icontains=filters['address'])
        if filters['age']:
            appointments = appointments.filter(age__icontains=filters['age'])
        if filters['mobile_number']:
            appointments = appointments.filter(mobile_number__icontains=filters['mobile_number'])
        if filters['doctor_id']:
            appointments = appointments.filter(doctor_id__doctor_name__icontains=filters['doctor_id'])
        if filters['service_id']:
            appointments = appointments.filter(service_id__service_name__icontains=filters['service_id'])
        if filters['appointment_date']:
            appointments = appointments.filter(appointment_date__date=filters['appointment_date'])
        if filters['status']:
            appointments = appointments.filter(status__icontains=filters['status'])

        # Pagination
        paginator = Paginator(appointments.order_by('appointment_date'), 10)
        page_number = request.GET.get('page')
        page_obj = paginator.get_page(page_number)

        # Add filters to context to preserve input values
        context = {'page_obj': page_obj, **filters}
        return render(request, "appointment_list.html", context)
    


def confirm_appointment(request,appointment_id):
    obj = Appointment.objects.get(id=appointment_id)
    obj.status = "confirmed"
    obj.save()
    return JsonResponse({"message": "Appointment confirmed", "status": obj.status})

def rejected_appointment(request,appointment_id):
    obj = Appointment.objects.get(id=appointment_id)
    obj.status = "rejected"
    obj.save()
    return JsonResponse({"message": "Appointment rejected", "status": obj.status})
