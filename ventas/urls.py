from django.urls import path
from . import views

urlpatterns = [
    path('', views.VentaListView.as_view(), name='venta_list'),
    path('create/', views.VentaCreateView.as_view(), name='venta_create'),
    path('<int:pk>/update/', views.VentaUpdateView.as_view(), name='venta_update'),
    path('<int:pk>/delete/', views.VentaDeleteView.as_view(), name='venta_delete'),
]