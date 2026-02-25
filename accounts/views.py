from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.models import User
from .forms import RegisterForm

def login_view(request):
    if request.method == "POST":
        login_inp = request.POST.get("login","").strip()
        pass_inp = request.POST.get("password","")
        user = authenticate(request, username=login_inp, password=pass_inp)
        if user is None:
            messages.error(request, "Неверный логин или пароль.")
        else:
            login(request, user)
            return redirect("orders")
    return render(request, "accounts/login.html")

def register_view(request):
    form = RegisterForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = User(username=form.cleaned_data["login"])
        user.set_password(form.cleaned_data["password"])
        user.email = form.cleaned_data["email"]
        user.save()
        
        return redirect("login")
    return render(request, "accounts/register.html", {"form": form})

def logout_view(request):
    logout(request)
    return redirect("login")
