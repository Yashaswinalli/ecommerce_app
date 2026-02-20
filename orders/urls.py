from django.urls import path
from . import views

urlpatterns = [
    path('create/', views.order_create, name='order_create'),
    path('history/', views.order_history, name='order_history'),
    path('dashboard/', views.admin_order_dashboard, name='admin_order_dashboard'),
    path('payment/<int:order_id>/', views.payment_process, name='payment_process'),
]
