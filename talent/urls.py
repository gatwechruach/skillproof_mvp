from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("passport/<int:profile_id>/", views.passport, name="passport"),
]
