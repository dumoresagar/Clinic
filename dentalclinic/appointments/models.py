from django.db import models

# Create your models here.


    

class Doctor(models.Model):
    doctor_name = models.CharField(max_length=100,blank=True,null=True)
    address = models.CharField(max_length=100,blank=True,null=True)
    mobile_number = models.CharField(max_length=10,blank=True,null=True)
    hospital_name = models.CharField(max_length=100,blank=True,null=True)

    def __str__(self):
        return self.doctor_name
    
class Service(models.Model):
    service_name = models.CharField(max_length=100,blank=True,null=True)

    def __str__(self):
        return self.service_name
class Appointment(models.Model):
    full_name = models.CharField(max_length=100,blank=True,null=True)
    address = models.CharField(max_length=100,blank=True,null=True)
    age = models.IntegerField(blank=True,null=True)
    mobile_number = models.CharField(max_length=10,blank=True,null=True)
    doctor_id = models.ForeignKey(Doctor,on_delete=models.CASCADE,blank=True,null=True,related_name='doctor_id')
    service_id = models.ForeignKey(Service,on_delete=models.CASCADE,blank=True,null=True,related_name='service_id')
    appointment_date = models.DateTimeField(blank=True,null=True)
     
    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('rejected', 'Rejected'),
    )
    status = models.CharField(
        max_length=10, 
        choices=STATUS_CHOICES, 
        default='pending'
    )

    def __str__(self):
        return self.full_name