from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("wiki", views.index, name="index"),
    path("wiki/<str:title>", views.entry,name="entry"),
    path("new_entry/", views.new_entry,name="new_entry"),
    path("aleat/", views.aleat,name="aleat"),
    path("edit/<str:title>", views.edit,name="edit"),
]
