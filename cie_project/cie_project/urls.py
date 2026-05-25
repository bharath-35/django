from django.urls import path, include

urlpatterns = [
    path('', include('cie_app.urls')),
]