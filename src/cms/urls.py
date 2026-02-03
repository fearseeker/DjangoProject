from django.urls import path
from src.main.views import dashboard
from .views import *
urlpatterns = [
    path("panel/", dashboard, name="dashboard"),
    path('a', at, name = 'at'),
    path('base', base, name = 'base'),

    # ПРОМО
    path("news_page/",   promo_list, {"promo_type": "N"}, name="news_page"),
    path("stocks_page/", promo_list, {"promo_type": "S"}, name="stocks_page"),
    # Добавление
    path('news/add/', news_add, name='news_add'),
    path('stock/add/', stock_add, name='stock_add'),
    # Редактирование
    path('news/edit/<int:pk>/', news_edit, name='news_edit'),
    path('stock/edit/<int:pk>/', stock_edit, name='stock_edit'),
    # Удаление
    path('news/delete/<int:pk>/', news_delete, name='news_delete'),
    path('stock/delete/<int:pk>/', stock_delete, name='stock_delete'),

    # СТРАНИЦЫ
    path("page/", page_list, name="page_list"),

    # Добавление
    path("pages/add/", page_add_user, name="page_add_user"),
    # Редактирование
    path("pages/contacts/edit/", contact_page_edit, name="contact_page_edit"),
    path("pages/edit/<int:pk>/", page_edit, name="page_edit"),
    path("pages/main/edit/", main_page_edit, name="main_page_edit"),
    # Удаление
    path('pages/delete/<int:pk>/', page_delete, name='page_delete'),

    # Кинотеатры и залы
    path('cinema_list/', cinema_list, name="cinema_list"),
    path('cinema/add/', cinema_add, name='cinema_add'),
    path('cinema/edit/<int:pk>/', cinema_edit, name='cinema_edit'),
    path('cinema/delete/<int:pk>/',cinema_delete, name='cinema_delete'),
    path('cinema/hall/add/', hall_add, name='hall_form'),
    path('hall/<int:pk>/delete/', hall_delete, name='hall_delete'),
    path('hall/<int:pk>/edit/', hall_edit, name='hall_edit'),
    # Фильмы
    path('movies/', movie_list, name='movie_list'),
    path('movie/add/', movie_add, name='movie_form'),
    path('movies/edit/<int:pk>/',movie_edit, name='movie_edit'),
    #Баннеры
    path('banners/add/', banners_page, name='banners_page'),
]