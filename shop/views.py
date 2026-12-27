from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db.models import Sum
from django.shortcuts import render, redirect, get_object_or_404
from .models import Product, Debt
from .forms import ProductForm, DebtForm, SignUpForm


def signup(request):
    form = SignUpForm(request.POST or None)
    if form.is_valid():
        user = form.save()
        login(request, user)
        return redirect('product_list')
    return render(request, 'shop/signup.html', {'form': form})


@login_required
def product_list(request):
    products = Product.objects.filter(owner=request.user)
    return render(request, 'shop/product_list.html', {'products': products})


@login_required
def product_add(request):
    form = ProductForm(request.POST or None)
    if form.is_valid():
        product = form.save(commit=False)
        product.owner = request.user
        product.save()
        return redirect('product_list')
    return render(request, 'shop/product_form.html', {'form': form})


@login_required
def product_edit(request, pk):
    product = get_object_or_404(Product, pk=pk, owner=request.user)
    form = ProductForm(request.POST or None, instance=product)
    if form.is_valid():
        form.save()
        return redirect('product_list')
    return render(request, 'shop/product_form.html', {'form': form})


@login_required
def product_delete(request, pk):
    product = get_object_or_404(Product, pk=pk, owner=request.user)
    if request.method == 'POST':
        product.delete()
    return redirect('product_list')


@login_required
def debt_list(request):
    form = DebtForm(request.POST or None)
    if form.is_valid():
        debt = form.save(commit=False)
        debt.owner = request.user
        debt.save()
        return redirect('debt_list')
    debts = Debt.objects.filter(owner=request.user, paid=False)
    total = debts.aggregate(Sum('amount'))['amount__sum'] or 0
    return render(request, 'shop/debt_list.html', {'debts': debts, 'form': form, 'total': total})


@login_required
def debt_paid(request, pk):
    debt = get_object_or_404(Debt, pk=pk, owner=request.user)
    if request.method == 'POST':
        debt.paid = True
        debt.save()
    return redirect('debt_list')



@login_required
def dashboard(request):
    products = Product.objects.filter(owner=request.user)
    debts = Debt.objects.filter(owner=request.user, paid=False)
    return render(request, 'shop/dashboard.html', {
        'count': products.count(),
        'value': sum(p.price * p.quantity for p in products),
        'total': debts.aggregate(Sum('amount'))['amount__sum'] or 0,
        'low': products.filter(quantity__lte=5),
    })