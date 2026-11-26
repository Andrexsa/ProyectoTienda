from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import Product, Store, User


class RegistrationForm(UserCreationForm):
    email = forms.EmailField()
    role = forms.ChoiceField(choices=User.Role.choices, label="Tipo de cuenta")
    interests = forms.CharField(required=False, label="Categorías que te interesan")
    store_name = forms.CharField(required=False, label="Nombre del comercio")
    neighborhood = forms.CharField(required=False, label="Barrio o zona")

    class Meta:
        model = User
        fields = ("username", "first_name", "last_name", "email", "role", "interests", "store_name", "neighborhood", "password1", "password2")

    def clean(self):
        data = super().clean()
        if data.get("role") == User.Role.MERCHANT and not data.get("store_name"):
            self.add_error("store_name", "Indica el nombre del comercio.")
        return data

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data["email"]
        user.role = self.cleaned_data["role"]
        user.interests = self.cleaned_data.get("interests", "")
        if commit:
            user.save()
            if user.role == User.Role.MERCHANT:
                Store.objects.create(owner=user, name=self.cleaned_data["store_name"], neighborhood=self.cleaned_data.get("neighborhood", ""))
        return user


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ("name", "category", "description", "price", "available")
        widgets = {"description": forms.Textarea(attrs={"rows": 3})}
