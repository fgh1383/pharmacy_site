from django.db import models
from django.contrib.auth.models import AbstractUser


class CustomUser(AbstractUser):
    ROLE_CHOICES = [
        ('pharmacist', 'داروساز'),
        ('technical_manager', 'مسئول فنی'),
        ('founder', 'مؤسس'),
        ('technician', 'تکنسین'),
    ]

    role = models.CharField(max_length=30, choices=ROLE_CHOICES, verbose_name="نقش", null=True, blank=True)
    phone_number = models.CharField(max_length=11, unique=True, verbose_name="شماره تلفن")
    telegram = models.CharField(max_length=100, blank=True, verbose_name="آیدی تلگرام")
    national_code = models.CharField(max_length=10, blank=True, null=True, verbose_name="کد ملی")
    medical_code = models.CharField(max_length=15, blank=True, null=True, verbose_name="کد نظام پزشکی")
    otp_code = models.CharField(max_length=6, blank=True, null=True, verbose_name="کد تایید پیامکی")
    is_verified = models.BooleanField(default=False, verbose_name="احراز هویت شده")

    def __str__(self):
        return self.get_full_name() or self.username

    class Meta:
        verbose_name = "کاربر"
        verbose_name_plural = "کاربران"


class Pharmacist(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name="pharmacist_profile")
    specialty = models.CharField(max_length=100, blank=True, null=True, verbose_name="تخصص")
    resume = models.FileField(upload_to="resumes/", blank=True, null=True, verbose_name="رزومه")
    license_image = models.ImageField(upload_to="licenses/", blank=True, null=True, verbose_name="تصویر پروانه اشتغال")

    def __str__(self):
        return f"داروساز: {self.user.get_full_name() or self.user.username}"

    class Meta:
        verbose_name = "داروساز"
        verbose_name_plural = "داروسازان"


class Pharmacy(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name="pharmacy_profile")
    name = models.CharField(max_length=200, verbose_name="نام داروخانه")
    address = models.TextField(verbose_name="آدرس داروخانه")
    city = models.CharField(max_length=100, verbose_name="شهر")
    phone = models.CharField(max_length=15, unique=True, verbose_name="شماره تماس")
    description = models.TextField(blank=True, null=True, verbose_name="توضیحات")

    def __str__(self):
        return f"داروخانه: {self.name}"

    class Meta:
        verbose_name = "داروخانه"
        verbose_name_plural = "داروخانه‌ها"


#  شیفت کاری
class Shift(models.Model):
    pharmacy = models.ForeignKey(Pharmacy, on_delete=models.CASCADE, related_name="shifts", verbose_name="داروخانه")
    title = models.CharField(max_length=200, default="شیفت جدید", verbose_name="عنوان شیفت")
    date = models.DateField(verbose_name="تاریخ")
    start_time = models.TimeField(verbose_name="ساعت شروع")
    end_time = models.TimeField(verbose_name="ساعت پایان")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ ایجاد")

    def __str__(self):
        return f"{self.pharmacy.name} - {self.date} ({self.start_time} تا {self.end_time})"

    class Meta:
        verbose_name = "شیفت"
        verbose_name_plural = "شیفت‌ها"
        ordering = ["-date", "-start_time"]


#  درخواست همکاری
class Application(models.Model):
    shift = models.ForeignKey(Shift, on_delete=models.CASCADE, related_name="applications", verbose_name="شیفت")
    pharmacist = models.ForeignKey(Pharmacist, on_delete=models.CASCADE, related_name="applications", verbose_name="داروساز")
    message = models.TextField(blank=True, null=True, verbose_name="پیام")
    STATUS_CHOICES = [
        ("pending", "در انتظار بررسی"),
        ("accepted", "تایید شده"),
        ("rejected", "رد شده"),
    ]
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending", verbose_name="وضعیت")
    applied_at = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ درخواست")

    def __str__(self):
        return f"{self.pharmacist.user.username} → {self.shift.title} ({self.get_status_display()})"

    class Meta:
        verbose_name = "درخواست همکاری"
        verbose_name_plural = "درخواست‌های همکاری"
        ordering = ["-applied_at"]

