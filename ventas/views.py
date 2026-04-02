from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from .models import Venta

class VentaListView(ListView):
    model = Venta
    template_name = 'ventas/venta_list.html'
    context_object_name = 'ventas'

class VentaCreateView(CreateView):
    model = Venta
    template_name = 'ventas/venta_form.html'
    fields = ['cliente', 'producto', 'cantidad', 'precio_unitario']
    success_url = reverse_lazy('venta_list')

class VentaUpdateView(UpdateView):
    model = Venta
    template_name = 'ventas/venta_form.html'
    fields = ['cliente', 'producto', 'cantidad', 'precio_unitario']
    success_url = reverse_lazy('venta_list')

class VentaDeleteView(DeleteView):
    model = Venta
    template_name = 'ventas/venta_confirm_delete.html'
    success_url = reverse_lazy('venta_list')
