from django.urls import path
from . import views

urlpatterns = [
    path('add/',views.AddAppointmentView.as_view(),name='add_appointment'),

]