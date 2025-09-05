from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("wiki/<str:title>", views.entry, name="entry"),
    path("search", views.search, name="search"),
    path("new_page", views.new_page, name="new_page"),
    path("edit/<str:title>", views.edit, name="edit"),
    path("wiki", views.random_entry, name="random_entry"),
    path("delete", views.delete, name="delete")
]
