
from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('add/', views.add_job, name='add_job'),
    path('details/<int:pk>/', views.job_details, name='job_details'),
    path('edit/<int:pk>/', views.edit_job, name='edit_job'),
    path('delete/<int:pk>/', views.delete_job, name='delete_job'),
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
]
