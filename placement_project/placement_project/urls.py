from django.urls import path, include

urlpatterns = [
    path('', include('placement_app.urls')),
]