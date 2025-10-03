from django.contrib import admin
from .models import Pharmacy, Shift


@admin.register(Pharmacy)
class PharmacyAdmin(admin.ModelAdmin):
    list_display = ('name', 'owner', 'phone', 'created_at')
    search_fields = ('name', 'phone', 'address')
    list_filter = ('created_at',)


@admin.register(Shift)
class ShiftAdmin(admin.ModelAdmin):
    list_display = ('pharmacy', 'start', 'end', 'status', 'reserved_by')
    list_filter = ('status', 'created_at')
    search_fields = ('pharmacy__name', 'reserved_by__username')
