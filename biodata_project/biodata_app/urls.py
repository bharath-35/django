from django.urls import path
from . import views

urlpatterns = [
    path('', views.biodata_form),
    path('display/', views.display_biodata),
]