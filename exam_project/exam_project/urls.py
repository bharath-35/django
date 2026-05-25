from django.urls import path, include

urlpatterns = [
    path('', include('exam_app.urls')),
]