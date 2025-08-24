from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('', include('email_app.urls')),
]