from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from django.db.models import Sum
from .models import AddCash, Expense
from .forms import CashRegisterForm, AddCashForm, ExpenseForm

@login_required
def DashboardPage(req):
    cash_records = AddCash.objects.filter(user=req.user).order_by('-datetime')
    expense_records = Expense.objects.filter(user=req.user).order_by('-datetime')
    
    total_income = cash_records.aggregate(Sum('amount'))['amount__sum'] or 0.0
    total_expense = expense_records.aggregate(Sum('amount'))['amount__sum'] or 0.0
    net_balance = total_income - total_expense

    context = {
        'cash_records': cash_records,
        'expense_records': expense_records,
        'total_income': total_income,
        'total_expense': total_expense,
        'net_balance': net_balance
    }
    return render(req, 'dashboard.html', context)


@login_required
def AddCashView(req):
    if req.method == 'POST':
        form = AddCashForm(req.POST)
        if form.is_valid():
            data = form.save(commit=False)
            data.user = req.user
            data.save()
            messages.success(req, 'Income cash added successfully!')
            return redirect('dashboard')
    else:
        form = AddCashForm()
    return render(req, 'baseform.html', {'form': form, 'title': 'Add New Cash / Income Source', 'btn': 'Add Cash'})


@login_required
def AddExpenseView(req):
    if req.method == 'POST':
        form = ExpenseForm(req.POST)
        if form.is_valid():
            data = form.save(commit=False)
            data.user = req.user
            data.save()
            messages.success(req, 'Expense logged successfully!')
            return redirect('dashboard')
    else:
        form = ExpenseForm()
    return render(req, 'baseform.html', {'form': form, 'title': 'Record New Expense', 'btn': 'Log Expense'})


@login_required
def ProfilePage(req):
    context = {
        'title': 'Profile Management',
        'user_data': req.user
    }
    return render(req, 'profile.html', context)


def RegisterPage(req):
    if req.user.is_authenticated:
        return redirect('dashboard')
        
    if req.method == 'POST':
        form = CashRegisterForm(req.POST)
        if form.is_valid():
            form.save()
            messages.success(req, 'Registration successful! Please login.')
            return redirect('login')
    else:
        form = CashRegisterForm()
    return render(req, 'authform.html', {'form': form, 'title': 'Create Account'})


def LoginPage(req):
    if req.user.is_authenticated:
        return redirect('dashboard')

    if req.method == 'POST':
        form = AuthenticationForm(req, data=req.POST)
        if form.is_valid():
            user = form.get_user()
            login(req, user)
            messages.success(req, 'Logged in successfully!')
            return redirect('dashboard')
        else:
            messages.error(req, 'Invalid username or password!')
    else:
        form = AuthenticationForm()
    return render(req, 'login.html', {'form': form, 'title': 'User Secure Login'})


def LogoutPage(req):
    logout(req)
    messages.success(req, 'Logged out successfully!')
    return redirect('login')
