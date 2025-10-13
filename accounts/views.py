from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
import random
from .forms import CustomUserCreationForm
from .models import CustomUser

# صفحه فرود (Landing)
def landing(request):
    return render(request, "landing.html")


# صفحه ورود
def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            messages.success(request, f"خوش آمدی {user.username} 🌸")

            # تشخیص نوع کاربر و ریدایرکت به داشبورد مخصوص
            if getattr(user, "is_pharmacy_owner", False):
                return redirect("pharmacies:dashboard_owner")
            elif getattr(user, "is_pharmacist", False):
                return redirect("pharmacies:dashboard_pharmacist")
            else:
                return redirect("pharmacies:available_shifts")
        else:
            messages.error(request, "❌ نام کاربری یا رمز عبور اشتباه است.")

    return render(request, "accounts/login.html")


# صفحه ثبت‌نام
def register_view(request):
    if request.method == "POST":
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.is_verified = False
            user.save()

            # تولید OTP 6 رقمی و ذخیره
            otp = f"{random.randint(0, 999999):06}"
            user.otp_code = otp
            user.save()

            # TODO: اینجا کد ارسال پیامک با سرویس دلخواهت بزن
            # e.g. send_sms(user.phone_number, f"کد تایید: {otp}")

            return redirect("accounts:verify_otp", user_id=user.id)
    else:
        form = CustomUserCreationForm()
    return render(request, "accounts/register.html", {"form": form})


def verify_otp_view(request, user_id):
    user = get_object_or_404(CustomUser, id=user_id)
    if request.method == "POST":
        code = request.POST.get("otp_code", "").strip()
        if code and user.otp_code and code == user.otp_code:
            user.is_verified = True
            user.otp_code = ""
            user.save()
            messages.success(request, "احراز هویت انجام شد. حالا وارد شوید.")
            return redirect("accounts:login")
        else:
            messages.error(request, "کد تایید نادرست است.")
    return render(request, "accounts/verify.html", {"user": user})

# خروج از حساب
@login_required
def logout_view(request):
    logout(request)
    messages.info(request, "با موفقیت از حساب کاربری خارج شدید 👋")
    return redirect("accounts:login")


# داشبورد کلی (در صورت نیاز)
@login_required
def dashboard_view(request):
    user = request.user

    # تشخیص خودکار نوع داشبورد
    if user.is_pharmacist:
        return redirect("pharmacies:dashboard_pharmacist")
    elif user.is_pharmacy_owner:
        return redirect("pharmacies:dashboard_owner")

    return render(request, "accounts/dashboard.html", {"user": user})
