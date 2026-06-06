from django.urls import path
from .views import *

urlpatterns = [
    path('dashboard/', DashboardPage, name='dashboard'),
    path('add-cash/', AddCashView, name='add_cash'),
    path('add-expense/', AddExpenseView, name='add_expense'),
    path('profile/', ProfilePage, name='profile_manage'),
    path('login/', LoginPage, name='login'),
    path('', RegisterPage, name='register'),
    path('logout/', LogoutPage, name='logout'),
]
