# views.py
from django.shortcuts import render
from django.views.generic import CreateView, FormView,UpdateView
from django.contrib.auth.views import LogoutView
from django.urls import reverse_lazy
from django.contrib.auth import login
from .forms import UserRegistrationForm, EmailAuthenticationForm
from django.contrib.auth.decorators import login_required
from django.urls import reverse_lazy
from .forms import UserRegistrationForm, UserProfileForm
from .models import User
from django.contrib.auth.mixins import LoginRequiredMixin


class CustomRegisterView(CreateView):
    form_class = UserRegistrationForm
    template_name = 'register.html'
    success_url = reverse_lazy('login')

    def form_valid(self, form):
        response = super().form_valid(form)
        # Add any post-registration logic here
        return response

class CustomLoginView(FormView):
    form_class = EmailAuthenticationForm
    template_name = 'login.html'  # your existing template
    success_url = reverse_lazy('dashboard')  # change to your home URL

    def form_valid(self, form):
        user = form.get_user()
        login(self.request, user)
        return super().form_valid(form)

class CustomLogoutView(LogoutView):
    next_page = reverse_lazy('login')

    def dispatch(self, request, *args, **kwargs):
        if request.method == "GET":
            return self.post(request, *args, **kwargs)
        return super().dispatch(request, *args, **kwargs)
    


# views.py

@login_required
def dashboard(request):
    context = {
        'user': request.user,
        # Add any other context data you want to display
    }
    return render(request, 'dashboard.html', context)


class ProfileUpdateView(LoginRequiredMixin, UpdateView):
    model = User
    form_class = UserProfileForm
    template_name = 'profile_edit.html'
    success_url = reverse_lazy('profile_edit')
    
    def get_object(self):
        return self.request.user
    
    def form_valid(self, form):
        # Handle file upload for user_image
        return super().form_valid(form)