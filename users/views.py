from django.contrib.auth.views import LoginView as DjangoLoginView
from django.contrib.auth.views import LogoutView as DjangoLogoutView
from django.urls import reverse_lazy
from django.views.generic import CreateView

from .forms import EmailAuthenticationForm, SignUpForm


class LoginView(DjangoLoginView):
    template_name = "users/login.html"
    authentication_form = EmailAuthenticationForm


class LogoutView(DjangoLogoutView):
    next_page = reverse_lazy("login")


class SignUpView(CreateView):
    form_class = SignUpForm
    template_name = "users/signup.html"
    success_url = reverse_lazy("login")
