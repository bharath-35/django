from django.urls import path, include

urlpatterns = [
    path('', include('biodata_app.urls')),
]