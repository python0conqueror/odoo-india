from django.urls import path
from . import views

urlpatterns = [
    path('apply/', views.leave_apply, name='leave_apply'),
    path('list/', views.leave_list, name='leave_list'),
    path('<int:pk>/<str:action>/', views.leave_action, name='leave_action'),
]
