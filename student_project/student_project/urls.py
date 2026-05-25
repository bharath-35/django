from django.urls import path, include

urlpatterns = [
    path('', include('student_app.urls')),
]