from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from .forms import ProductForm, RegistrationForm
from .models import Product, Store, User
from .recommendations import recommend_for


def home(request):
    products = Product.objects.filter(available=True, store__active=True).select_related("store")
    query = request.GET.get("q", "").strip()
    if query:
        products = products.filter(Q(name__icontains=query) | Q(category__icontains=query) | Q(store__name__icontains=query))
    suggestions = recommend_for(request.user) if request.user.is_authenticated else [(p, "Disponible en un comercio local.") for p in products.order_by("-created_at")[:6]]
    return render(request, "mercado_local/home.html", {"products": products, "suggestions": suggestions, "query": query})


def register(request):
    if request.user.is_authenticated:
        return redirect("home")
    form = RegistrationForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, "Tu cuenta quedó creada.")
        return redirect("dashboard" if user.role == User.Role.MERCHANT else "home")
    return render(request, "registration/register.html", {"form": form})


@login_required
def dashboard(request):
    if request.user.role != User.Role.MERCHANT:
        return redirect("home")
    store = get_object_or_404(Store, owner=request.user)
    return render(request, "mercado_local/dashboard.html", {"store": store, "products": store.products.all()})


def merchant_store(user):
    if user.role != User.Role.MERCHANT:
        raise PermissionDenied
    return get_object_or_404(Store, owner=user)


@login_required
def product_create(request):
    store = merchant_store(request.user)
    form = ProductForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        item = form.save(commit=False)
        item.store = store
        item.save()
        messages.success(request, "Producto creado.")
        return redirect("dashboard")
    return render(request, "mercado_local/product_form.html", {"form": form, "title": "Agregar producto"})


@login_required
def product_edit(request, pk):
    store = merchant_store(request.user)
    item = get_object_or_404(Product, pk=pk, store=store)
    form = ProductForm(request.POST or None, instance=item)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Producto actualizado.")
        return redirect("dashboard")
    return render(request, "mercado_local/product_form.html", {"form": form, "title": "Editar producto"})


@login_required
def product_delete(request, pk):
    store = merchant_store(request.user)
    item = get_object_or_404(Product, pk=pk, store=store)
    if request.method == "POST":
        item.delete()
        messages.success(request, "Producto eliminado.")
        return redirect("dashboard")
    return render(request, "mercado_local/product_confirm_delete.html", {"product": item})
