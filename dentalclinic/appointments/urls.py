from django.urls import path
from . import views

urlpatterns = [
    path('add/',views.AddAppointmentView.as_view(),name='add_appointment'),
    path('appointments/', views.AppointmentListView.as_view(), name='appointment_list'),


]