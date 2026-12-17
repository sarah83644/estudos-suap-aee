from django.urls import path
from views import ListarPEIsView

urls = [
    path("", ListarPEIsView.as_view(), name="index"),
]