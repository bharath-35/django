from django.urls import path
from . import views

urlpatterns = [
    path('', views.add_employee),
    path('list/', views.high_salary),
]