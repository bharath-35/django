from django.urls import path
from . import views

urlpatterns = [
    path('', views.add_student),
    path('update/', views.update_grade),
]