from django import forms

class InputForm(forms.Form):
    name = forms.CharField(max_length=30)
    email = forms.EmailField()
    password = forms.CharField(widget=forms.PasswordInput())

class SignupForm(forms.Form):
    username = forms.CharField(max_length=30)
    email = forms.EmailField()
    password = forms.CharField(widget=forms.PasswordInput())

from .models import User
class SignupForm1(forms.ModelForm):
    class Meta:
        model = User
        fields= "__all__"

from .models import Blogpost
class Blogpostform(forms.ModelForm):
    class Meta:
        model = Blogpost
        fields = "__all__"







class LoginForm(forms.Form):
    username = forms.CharField(max_length=30)
    email = forms.EmailField()
    password = forms.CharField(widget=forms.PasswordInput())

class ForgotForm(forms.Form):
    username = forms.CharField(max_length=30)
    password = forms.CharField(widget=forms.PasswordInput())
    sec_que = forms.CharField()