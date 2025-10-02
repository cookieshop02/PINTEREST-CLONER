from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]
from django import forms
from .models import CatImage, Board

class CatImageForm(forms.ModelForm):
    class Meta:
        model = CatImage
        fields = ['title', 'image', 'board']

class BoardForm(forms.ModelForm):
    class Meta:
        model = Board
        fields = ['name']
