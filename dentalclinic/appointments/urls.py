from django.urls import path
from . import views
from .views import confirm_appointment,rejected_appointment
urlpatterns = [
    path('add/',views.AddAppointmentView.as_view(),name='add_appointment'),
    path('appointments/', views.AppointmentListView.as_view(), name='appointment_list'),
    path('confirm/<int:appointment_id>/',confirm_appointment, name='confirm'),
    path('rejected/<int:appointment_id>/',rejected_appointment, name='rejected'),



]