from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import Product, Debt


class SignUpForm(UserCreationForm):
    username = forms.EmailField(label='Email')


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'price', 'quantity']


class DebtForm(forms.ModelForm):
    class Meta:
        model = Debt
        fields = ['customer', 'amount']