"""Defines URL schemes for users """
from django.urls import path, include

urlpatterns = [
    path('', include('django.contrib.auth.urls')),
]