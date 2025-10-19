from django.shortcuts import render
from django.urls import reverse_lazy
from .models import *
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
)


# Create your views here.
class ListClientes(ListView):
    model = Clientes
    template_name = "clientes_list.html"
    context_object_name = "clientes"


class DetailClient(DetailView):
    model = Clientes
    template_name = "detalle_cliente.html"
    context_object_name = "cliente"


class CreateClient(CreateView):
    model = Clientes
    template_name = "create_client.html"
    fields = ["nombre", "apellido", "email", "telefono", "genero"]
    success_url = reverse_lazy("listar-clientes")


class UpdateClient(UpdateView):
    model = Clientes
    template_name = "update_cliente.html"
    fields = ["email", "telefono"]
    context_object_name = "cliente"
    success_url = reverse_lazy("listar-clientes")


class DeleteClient(DeleteView):
    model = Clientes
    template_name = "delete_cliente.html"
    context_object_name = "cliente"
    success_url = reverse_lazy("listar-clientes")
