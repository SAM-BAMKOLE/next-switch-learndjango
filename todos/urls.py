from django.urls import path
from .views import *

urlpatterns = [
    path("", index, name="index"),
    path("todo/", todo, name="todos"),
    path("todo/create/", create_todo, name="create_todo"),
    path("todo/<int:id>", update_todo, name="update_todo"),
    path("todo/delete/<int:id>", delete_todo, name="delete_todo"),
]
