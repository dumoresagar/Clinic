from django import template
from appointments.models import *
from datetime import timedelta
from django.utils import timezone

register = template.Library()


@register.simple_tag
def url_replace(request, **kwargs):
    query = request.GET.copy()
    for k, v in kwargs.items():
        query[k] = v
    return query.urlencode()


@register.simple_tag
def get_appointment_stats():
    today = timezone.now().date()
    one_week_ago = timezone.now() - timedelta(days=7)
    
    return {
        'today': Appointment.objects.filter(appointment_date__date=today).count(),
        'last_week': Appointment.objects.filter(appointment_date__gte=one_week_ago).count(),
        'month': Appointment.objects.filter(
            appointment_date__month=today.month,
            appointment_date__year=today.year
        ).count(),
        'total': Appointment.objects.count(),
        'rejected': Appointment.objects.filter(status='rejected').count()
    }