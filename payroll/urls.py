from django.urls import path
from . import views

urlpatterns = [
    path('list/', views.payroll_list, name='payroll_list'),
    path('<int:pk>/', views.payroll_detail, name='payroll_detail'),
]
