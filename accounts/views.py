from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .forms import CustomUserCreationForm
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
def landing(request):
    return render(request, 'landing.html')

def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            
            if getattr(user, 'is_pharmacy_owner', False):
                return redirect("pharmacies:dashboard_owner")
            if getattr(user, 'is_pharmacist', False):
                return redirect("pharmacies:dashboard_pharmacist")
            
            return redirect("pharmacies:available_shifts")
        else:
            messages.error(request, "نام کاربری یا رمز عبور اشتباه است.")
    return render(request, "accounts/login.html")


def register_view(request):
    if request.method == "POST":
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            is_pharmacist = request.POST.get("is_pharmacist") == "true"
            is_pharmacy_owner = request.POST.get("is_pharmacy_owner") == "true"

            user.is_pharmacist = is_pharmacist
            user.is_pharmacy_owner = is_pharmacy_owner
            user.save()

            login(request, user)  
            messages.success(request, "ثبت‌نام موفقیت‌آمیز بود. خوش آمدید!")

            if user.is_pharmacy_owner:
                return redirect("pharmacies:dashboard_owner")
            if user.is_pharmacist:
                return redirect("pharmacies:dashboard_pharmacist")

            return redirect("pharmacies:available_shifts")  
    else:
        form = CustomUserCreationForm()

    return render(request, "accounts/register.html", {"form": form})


def logout_view(request):
    logout(request)
    return redirect("accounts:login")

def dashboard_view(request):
    return render(request, 'accounts/dashboard.html')