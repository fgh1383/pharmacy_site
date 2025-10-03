from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User, Pharmacist, Pharmacy


class CustomUserCreationForm(UserCreationForm):
    ROLE_CHOICES = [
        ('pharmacist', 'ثبت‌نام به عنوان داروساز'),
        ('pharmacy_owner', 'ثبت‌نام به عنوان صاحب داروخانه'),
    ]

    role = forms.ChoiceField(
        choices=ROLE_CHOICES,
        widget=forms.RadioSelect(attrs={"class": "role-radio"}),
        label=""  # حذف متن لیبل تا تکراری نمایش داده نشه
    )

    username = forms.CharField(label="نام کاربری", max_length=150)
    email = forms.EmailField(label="آدرس ایمیل")
    phone = forms.CharField(label="تلفن")
    telegram = forms.CharField(label="تلگرام", required=False)
    national_medical_id = forms.CharField(label="کد ملی پزشکی")
    password1 = forms.CharField(label="رمز عبور", widget=forms.PasswordInput)
    password2 = forms.CharField(label="تایید رمز عبور", widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = (
            "username",
            "email",
            "phone",
            "telegram",
            "national_medical_id",
            "password1",
            "password2",
            "role"
        )

    def save(self, commit=True):
        user = super().save(commit=False)
        role = self.cleaned_data.get("role")

        if role == "pharmacist":
            user.is_pharmacist = True
        elif role == "pharmacy_owner":
            user.is_pharmacy_owner = True

        if commit:
            user.save()

            if user.is_pharmacist:
                Pharmacist.objects.create(user=user, phone=user.phone)
            elif user.is_pharmacy_owner:
                Pharmacy.objects.create(
                    user=user,
                    phone=user.phone,
                    name=f"داروخانه {user.username}",
                    address="—"
                )

        return user
