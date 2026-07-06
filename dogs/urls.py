from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('admin-dashboard/add/', views.dog_create, name='dog_create'),
    path('admin-dashboard/edit/<int:pk>/', views.dog_update, name='dog_update'),
    path('admin-dashboard/delete/<int:pk>/', views.dog_delete, name='dog_delete'),
]
