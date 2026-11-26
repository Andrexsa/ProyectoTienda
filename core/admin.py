from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Product, Store, User


@admin.register(User)
class MercadoUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (("MercadoLocal", {"fields": ("role", "interests")}),)
    list_display = ("username", "email", "role", "is_staff")
    list_filter = ("role", "is_staff")


@admin.register(Store)
class StoreAdmin(admin.ModelAdmin):
    list_display = ("name", "owner", "neighborhood", "active")
    search_fields = ("name", "owner__username", "neighborhood")
    list_filter = ("active",)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "store", "category", "price", "available")
    search_fields = ("name", "category", "store__name")
    list_filter = ("available", "category")
