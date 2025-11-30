# reclamos/urls.py
from django.urls import path
from reclamos.views import (
    ListaReclamosView,
    DetalleReclamoView,
    CrearReclamoView,
    EditarReclamoView,
    EliminarReclamoView,
    ResolverReclamoView,
    ListaReclamosResueltosView,
    MisReclamosView,
)

urlpatterns = [
    # Vistas de usuarios normales
    path('', ListaReclamosView.as_view(), name='lista_reclamos'),
    path('detalle/<int:pk>/', DetalleReclamoView.as_view(), name='detalle_reclamo'),
    path('resolver/<int:pk>/', ResolverReclamoView.as_view(), name='resolver_reclamo'),

    # Vistas de administradores
    path('crear/', CrearReclamoView.as_view(), name='crear_reclamo'),
    path('editar/<int:pk>/', EditarReclamoView.as_view(), name='editar_reclamo'),
    path('eliminar/<int:pk>/', EliminarReclamoView.as_view(), name='eliminar_reclamo'),
    path('reclamos/resueltos/', ListaReclamosResueltosView.as_view(), name='lista_reclamos_resueltos'),
    path('mis-reclamos/', MisReclamosView.as_view(), name='mis_reclamos'),
]
