from django.urls import path
from . import views

urlpatterns = [
    path("profile.html/", views.profile, name="profile.html"),
    path("edit/", views.edit_profile, name="edit_profile"),
]