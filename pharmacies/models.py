from django.db import models
from django.conf import settings


class Pharmacy(models.Model):
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='pharmacies'
    )
    name = models.CharField(max_length=255)
    phone = models.CharField(max_length=30)
    address = models.CharField(max_length=512)
    city = models.CharField(max_length=100, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    description = models.TextField(blank=True, null=True)
    def __str__(self):
        return self.name


class Shift(models.Model):
    STATUS_OPEN = 'open'
    STATUS_RESERVED = 'reserved'
    STATUS_CLOSED = 'closed'

    STATUS_CHOICES = [
        (STATUS_OPEN, 'باز'),
        (STATUS_RESERVED, 'رزرو شده'),
        (STATUS_CLOSED, 'اتمام'),
    ]

    pharmacy = models.ForeignKey(
        Pharmacy,
        on_delete=models.CASCADE,
        related_name='shifts'
    )
    start = models.DateTimeField()
    end = models.DateTimeField()
    slots = models.PositiveIntegerField(default=1)
    reserved_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name='reserved_shifts'
    )
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_OPEN)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.pharmacy.name} — {self.start.strftime('%Y-%m-%d %H:%M')}"

