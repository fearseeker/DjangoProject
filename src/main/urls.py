from django.urls import path
from .views import contact, about, train

urlpatterns = [
    path("", contact, name="HomePage"),
    path("about/", about, name="about"),
    path("train/", train, name="training"),
]