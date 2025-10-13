from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, Pharmacist, Pharmacy

@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    model = CustomUser
    fieldsets = UserAdmin.fieldsets + (
        (None, {'fields': ('role','phone_number','telegram','national_code','medical_code','is_verified')}),
    )
    list_display = ('username','email','role','phone_number','is_verified')
