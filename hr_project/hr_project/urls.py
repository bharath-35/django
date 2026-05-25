from django.urls import path, include

urlpatterns = [
    path('', include('hr_app.urls')),
]