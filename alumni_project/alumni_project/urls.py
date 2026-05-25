from django.urls import path, include

urlpatterns = [
    path('', include('alumni_app.urls')),
]