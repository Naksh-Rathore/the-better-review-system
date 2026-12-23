from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages

def login_page(request):
    if request.user.is_authenticated:
        return redirect("core:home")

    if request.method != "POST":
        return render(request, "accounts/login.html")

    username = request.POST.get("username")
    password = request.POST.get("password")

    user = authenticate(username=username, password=password)

    if user is not None:
        login(request, user)
        return redirect("core:home")
    else:
        messages.error(request, "User could not be logged in")

def logout_page(request):
    logout(request)
    return redirect("core:home")