# urls.py
from django.urls import path
from .views import CustomRegisterView, CustomLoginView, CustomLogoutView,dashboard,ProfileUpdateView

urlpatterns = [
    path('register/', CustomRegisterView.as_view(), name='register'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', CustomLogoutView.as_view(), name='logout'),
    path('dashboard/', dashboard, name='dashboard'),
    path('profile/edit/', ProfileUpdateView.as_view(), name='profile_edit'),


]