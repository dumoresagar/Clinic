from django.contrib import admin
from .models import *
from django import forms
from import_export.admin import ImportExportModelAdmin
from . import models
# Register your models here.
class AppointmentAdminForm(forms.ModelForm):

    class Meta:
        model = models.Appointment
        fields = "__all__"


class AppointmentAdmin(ImportExportModelAdmin,admin.ModelAdmin):
    form =AppointmentAdminForm 
    list_display = [
        "full_name",
        "address",
        "age",
        "mobile_number",
        "doctor_id",
        "service_id",
        "appointment_date"
    ]

admin.site.register(Doctor)
admin.site.register(Service)
admin.site.register(models.Appointment,AppointmentAdmin)