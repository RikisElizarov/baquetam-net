from django import forms
from django.contrib.auth.models import User
import re

RE_FULLNAME = re.compile(r"^[А-Яа-яЁё\s]+$")
RE_PHONE = re.compile(r"^\+7\(\d{3}\)-\d{3}-\d{2}-\d{2}$")

class RegisterForm(forms.Form):
    login = forms.CharField(max_length=150)
    password = forms.CharField(widget=forms.PasswordInput, min_length=8)
    full_name = forms.CharField(max_length=120)
    phone = forms.CharField(max_length=20)
    email = forms.EmailField()

    def clean_login(self):
        login = self.cleaned_data["login"]
        if User.objects.filter(username=login).exists():
            raise forms.ValidationError("Логин уже занят.")
        return login

    def clean_full_name(self):
        v = self.cleaned_data["full_name"].strip()
        if not RE_FULLNAME.match(v):
            raise forms.ValidationError("ФИО: только кириллица и пробелы.")
        return v

    def clean_phone(self):
        v = self.cleaned_data["phone"].strip()
        if not RE_PHONE.match(v):
            raise forms.ValidationError("Телефон в формате +7(XXX)-XXX-XX-XX.")
        return v
