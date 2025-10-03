from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView
from .models import Pharmacy, Shift
from .forms import PharmacyForm, ShiftForm


# ================================
# صفحه اصلی
# ================================
def landing_view(request):
    return render(request, "pharmacies/landing.html")


# ================================
# داروخانه‌ها
# ================================
class MyPharmaciesView(LoginRequiredMixin, ListView):
    model = Pharmacy
    template_name = "pharmacies/my_pharmacies.html"
    context_object_name = "pharmacies"
    login_url = "accounts:login"

    def get_queryset(self):
        return Pharmacy.objects.filter(owner=self.request.user)


@login_required(login_url="accounts:login")
def create_pharmacy(request):
    if request.method == "POST":
        form = PharmacyForm(request.POST)
        if form.is_valid():
            pharmacy = form.save(commit=False)
            pharmacy.owner = request.user
            pharmacy.save()
            return redirect("pharmacies:my_pharmacies")
    else:
        form = PharmacyForm()
    return render(request, "pharmacies/create_pharmacy.html", {"form": form})


def pharmacy_detail(request, pk):
    pharmacy = get_object_or_404(Pharmacy, pk=pk)
    return render(request, "pharmacies/pharmacy_detail.html", {"pharmacy": pharmacy})


# ================================
# شیفت‌ها
# ================================
@login_required(login_url="accounts:login")
def create_shift(request, pharmacy_id):
    pharmacy = get_object_or_404(Pharmacy, pk=pharmacy_id)
    if request.method == "POST":
        form = ShiftForm(request.POST)
        if form.is_valid():
            shift = form.save(commit=False)
            shift.pharmacy = pharmacy
            shift.save()
            return redirect("pharmacies:shift_list")
    else:
        form = ShiftForm()
    return render(request, "pharmacies/create_shift.html", {"form": form, "pharmacy": pharmacy})


def available_shifts(request):
    shifts = Shift.objects.filter(reserved_by__isnull=True)
    return render(request, "pharmacies/available_shifts.html", {"shifts": shifts})


@login_required(login_url="accounts:login")
def reserve_shift(request, shift_id):
    shift = get_object_or_404(Shift, pk=shift_id)
    if not shift.is_reserved:
        shift.is_reserved = True
        shift.reserved_by = request.user
        shift.save()
    return redirect("pharmacies:available_shifts")


def shift_list(request):
    shifts = Shift.objects.all()
    return render(request, "pharmacies/shift_list.html", {"shifts": shifts})


def shift_detail(request, pk):
    shift = get_object_or_404(Shift, pk=pk)
    return render(request, "pharmacies/shift_detail.html", {"shift": shift})


@login_required(login_url="accounts:login")
def shift_create(request):
    if request.method == "POST":
        form = ShiftForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("pharmacies:shift_list")
    else:
        form = ShiftForm()
    return render(request, "pharmacies/shift_form.html", {"form": form})


@login_required(login_url="accounts:login")
def shift_edit(request, pk):
    shift = get_object_or_404(Shift, pk=pk)
    if request.method == "POST":
        form = ShiftForm(request.POST, instance=shift)
        if form.is_valid():
            form.save()
            return redirect("pharmacies:shift_list")
    else:
        form = ShiftForm(instance=shift)
    return render(request, "pharmacies/shift_form.html", {"form": form})


@login_required(login_url="accounts:login")
def shift_delete(request, pk):
    shift = get_object_or_404(Shift, pk=pk)
    if request.method == "POST":
        shift.delete()
        return redirect("pharmacies:shift_list")
    return render(request, "pharmacies/shift_confirm_delete.html", {"shift": shift})


# ================================
# داشبوردها
# ================================
@login_required(login_url="accounts:login")
def dashboard_owner(request):
    return render(request, "pharmacies/dashboard_owner.html")


@login_required(login_url="accounts:login")
def dashboard_pharmacist(request):
    return render(request, "pharmacies/dashboard_pharmacist.html")
