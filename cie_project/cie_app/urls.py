from django.urls import path
from . import views

urlpatterns = [
    path('', views.add_student),
    path('low/', views.low_cie_students),
]