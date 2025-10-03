from django.db import models
from django.contrib.auth.models import AbstractUser


# یوزر سفارشی
class User(AbstractUser):
    phone = models.CharField(max_length=30, blank=True)
    telegram = models.CharField(max_length=100, blank=True)
    national_medical_id = models.CharField(max_length=80, blank=True)
    is_pharmacist = models.BooleanField(default=False)
    is_pharmacy_owner = models.BooleanField(default=False)

    def __str__(self):
        return self.get_full_name() or self.username


# پروفایل داروساز
class Pharmacist(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="pharmacist_profile")
    specialty = models.CharField(max_length=100, blank=True, null=True)
    resume = models.FileField(upload_to="resumes/", blank=True, null=True)

    def __str__(self):
        return f"داروساز: {self.user.get_full_name() or self.user.username}"


# پروفایل داروخانه
class Pharmacy(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="pharmacy_profile")
    name = models.CharField(max_length=200)
    address = models.TextField()
    phone = models.CharField(max_length=15, unique=True)

    def __str__(self):
        return f"داروخانه: {self.name}"


# شیفت کاری
class Shift(models.Model):
    pharmacy = models.ForeignKey(Pharmacy, on_delete=models.CASCADE, related_name="shifts")
    title = models.CharField(max_length=200, default="شیفت جدید")
    date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.pharmacy.name} - {self.date} ({self.start_time} تا {self.end_time})"


# درخواست همکاری
class Application(models.Model):
    shift = models.ForeignKey(Shift, on_delete=models.CASCADE, related_name="applications")
    pharmacist = models.ForeignKey(Pharmacist, on_delete=models.CASCADE, related_name="applications")
    message = models.TextField(blank=True, null=True)
    status_choices = [
        ("pending", "در انتظار بررسی"),
        ("accepted", "تایید شده"),
        ("rejected", "رد شده"),
    ]
    status = models.CharField(max_length=20, choices=status_choices, default="pending")
    applied_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.pharmacist.user.username} → {self.shift.title} ({self.status})"
