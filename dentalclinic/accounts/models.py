from django.contrib.auth.models import Group
from email.policy import default
from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils import timezone
from accounts.managers import UserManager
from phonenumber_field.modelfields import PhoneNumberField
from django.db.models import signals
from django.db.models.signals import post_save
from django.dispatch import receiver
from rest_framework.authtoken.models import Token

GENDER_CHOICES = (
    ("male", "Male"),
    ("female", "Female"),
    ("other", "Other"),
    ("", "Prefer not to say"),  # Optional blank choice
)

class User(AbstractUser):
    username = None
    role = models.CharField(max_length=20, error_messages={"required": "Role must be provided"})
    gender = models.CharField(
            max_length=10,
            choices=GENDER_CHOICES,
            blank=True,
            default="",
            verbose_name="Gender")    
    created_at = models.DateTimeField(default=timezone.now, )
    address = models.CharField(max_length=250, blank=True, null=True, default='')
    phone_number = PhoneNumberField(null=True, blank=False, unique=True)
    age = models.CharField(max_length=250, blank=True, null=True)
    user_image = models.ImageField(upload_to='images', blank=True, null=True)
    notification = models.CharField(max_length=10, blank=True, null=True, default="")
    last_message = models.DateTimeField(default=None, null=True, blank=True)
    phone_number_verified = models.BooleanField(default=False)
    email_verified = models.BooleanField(default=False)
    email = models.EmailField(
        unique=True,
        blank=False,
        error_messages={
            "unique": "A user with that email already exists.",
        },
    )


    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []

    def __unicode__(self):
        return self.email

    objects = UserManager()

    class Meta:
        ordering = ('id',)

    def __str__(self) -> str:
        return str(self.first_name)




@receiver(post_save, sender=User)
def generate_user_token(sender, instance=None, created=False, **kwargs):
    if created:
        Token.objects.create(user=instance)


class sent_otp(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, unique=True)
    otp = models.IntegerField()
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return str(self.user.phone_number)