from django.urls import path
from . import views

app_name = 'topup'

urlpatterns = [
    path('api/topup/', views.topup_view, name='topup_api'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
] 