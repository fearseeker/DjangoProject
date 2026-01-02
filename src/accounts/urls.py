from django.urls import path
from .views import login_user, register_user, logout_user, user_list, user_edit, user_delete

urlpatterns = [
    path("login/" , login_user, name="login"),
    path("logout/", logout_user, name="logout"),
    path("register/", register_user, name="register"),
    path('users/', user_list, name='user_list'),
    path('users/edit/<int:pk>/', user_edit, name='user_edit'),
    path('users/delete/<int:pk>/', user_delete, name='user_delete'),
]