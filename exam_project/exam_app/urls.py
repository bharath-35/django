from django.urls import path
from . import views

urlpatterns = [
    path('', views.add_student),
    path('o-grade/', views.o_grade_students),
]