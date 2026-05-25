from django.urls import path, include

urlpatterns = [
    path('', include('faculty_app.urls')),
]