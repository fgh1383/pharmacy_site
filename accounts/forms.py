from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User, Pharmacist, Pharmacy


class CustomUserCreationForm(UserCreationForm):
    ROLE_CHOICES = [
        ('pharmacist', 'داروساز'),
        ('technical_manager', 'مسئول فنی'),
        ('founder', 'مؤسس داروخانه'),
        ('technician', 'تکنسین دارویی'),
    ]

    role = forms.ChoiceField(
        choices=ROLE_CHOICES,
        widget=forms.RadioSelect(attrs={"class": "role-radio"}),
        label="نقش خود را انتخاب کنید"
    )

    username = forms.CharField(label="نام کاربری", max_length=150)
    email = forms.EmailField(label="آدرس ایمیل")
    phone = forms.CharField(label="شماره تماس", max_length=30)
    telegram = forms.CharField(label="آیدی تلگرام", required=False)

    national_code = forms.CharField(
        label="کد ملی",
        max_length=10,
        required=False,
        widget=forms.TextInput(attrs={"placeholder": "برای غیر داروسازها الزامی است"})
    )
    medical_code = forms.CharField(
        label="کد نظام پزشکی",
        max_length=20,
        required=False,
        widget=forms.TextInput(attrs={"placeholder": "فقط برای داروساز"})
    )

    password1 = forms.CharField(label="رمز عبور", widget=forms.PasswordInput)
    password2 = forms.CharField(label="تأیید رمز عبور", widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = (
            "username",
            "email",
            "phone",
            "telegram",
            "national_code",
            "medical_code",
            "password1",
            "password2",
            "role",
        )

    def clean(self):
        cleaned_data = super().clean()
        role = cleaned_data.get("role")
        national_code = cleaned_data.get("national_code")
        medical_code = cleaned_data.get("medical_code")

        # اعتبارسنجی مخصوص هر نقش
        if role == "pharmacist" and not medical_code:
            self.add_error("medical_code", "کد نظام پزشکی برای داروساز الزامی است.")
        elif role != "pharmacist" and not national_code:
            self.add_error("national_code", "کد ملی برای غیر داروساز الزامی است.")

        return cleaned_data

    def save(self, commit=True):
        user = super().save(commit=False)
        role = self.cleaned_data.get("role")

        # تعیین نقش در مدل User
        if role == "pharmacist":
            user.is_pharmacist = True
            user.national_medical_id = self.cleaned_data.get("medical_code")
        elif role == "founder" or role == "technical_manager" or role == "technician":
            user.is_pharmacy_owner = True
            user.national_medical_id = self.cleaned_data.get("national_code")

        if commit:
            user.save()

            # ساخت پروفایل مربوطه
            if user.is_pharmacist:
                Pharmacist.objects.create(
                    user=user,
                    specialty="",
                    resume=None
                )
            elif user.is_pharmacy_owner:
                Pharmacy.objects.create(
                    user=user,
                    name=f"داروخانه {user.username}",
                    address="—",
                    phone=user.phone
                )

        return user
