from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
    path('vulnerable/', views.vulnerable),
    path('secure/', views.secure),
]