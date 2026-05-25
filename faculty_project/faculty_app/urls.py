from django.urls import path
from . import views

urlpatterns = [
    path('', views.add_faculty),
    path('list/', views.cse_professors),
]