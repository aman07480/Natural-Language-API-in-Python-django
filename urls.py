# urls.py
from django.urls import path
from .views import NaturalQueryAPI

urlpatterns = [
    path("nl-query/", NaturalQueryAPI.as_view()),
]
