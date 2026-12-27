from django import forms
from .models import Product, Debt


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'price', 'quantity']


class DebtForm(forms.ModelForm):
    class Meta:
        model = Debt
        fields = ['customer', 'amount']