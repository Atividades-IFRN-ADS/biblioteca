from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm

from .models import User


class EmailAuthenticationForm(AuthenticationForm):
    username = forms.EmailField(label="E-mail")


class SignUpForm(UserCreationForm):
    class Meta:
        model = User
        fields = ("email",)
        labels = {"email": "E-mail"}
