from django.urls import path
from . import views

urlpatterns = [
    path('', views.add_student),
    path('list/', views.student_list),
    path('delete/', views.delete_unpaid),
]