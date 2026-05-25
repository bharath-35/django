from django.urls import path, include

urlpatterns = [

    path('', include('feedback_app.urls')),
]