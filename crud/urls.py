from .views import *
from django.urls import path

urlpatterns = [
    path("listar/", ListClientes.as_view(), name="listar-clientes"),
    path(
        "detalle-cliente/<int:pk>/",
        DetailClient.as_view(),
        name="detalle-cliente",
    ),
    path("crear-cliente/", CreateClient.as_view(), name="crear-cliente"),
    path("update-cliente/<int:pk>/", UpdateClient.as_view(), name="update-cliente"),
    path("delete-cliente/<int:pk>/", DeleteClient.as_view(), name="eliminar-cliente"),
]
