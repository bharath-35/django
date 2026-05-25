from django.urls import path
from . import views

urlpatterns = [
    path('', views.add_alumni),
    path('result/', views.filter_year),
]