from django import forms
from .models import Pharmacy, Shift


class PharmacyForm(forms.ModelForm):
    class Meta:
        model = Pharmacy
        fields = ["name", "address", "city", "phone", "description"]
        labels = {
            "name": "نام داروخانه",
            "address": "آدرس داروخانه",
            "city": "شهر خود را وارد کنید",
            "phone": "شماره تماس",
            "description": "توضیحات",
        }

    def clean_phone(self):
        phone = self.cleaned_data.get('phone')
        if not phone.isdigit():
            raise forms.ValidationError("شماره تماس باید فقط شامل عدد باشد.")
        return phone


class ShiftForm(forms.ModelForm):
    class Meta:
        model = Shift
        fields = ['start', 'end', 'slots', 'pharmacy', 'status']
        widgets = {
            'start': forms.DateTimeInput(attrs={
                'type': 'datetime-local',
                'class': 'form-control'
            }),
            'end': forms.DateTimeInput(attrs={
                'type': 'datetime-local',
                'class': 'form-control'
            }),
            'slots': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 1
            }),
        }

    def clean(self):
        cleaned_data = super().clean()
        start = cleaned_data.get('start')
        end = cleaned_data.get('end')

        if start and end and start >= end:
            raise forms.ValidationError("زمان شروع باید قبل از زمان پایان باشد.")
        return cleaned_data
