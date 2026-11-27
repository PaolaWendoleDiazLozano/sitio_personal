from django.urls import path
from .views import (
    VistaPaginaInicio,
    VistaAcercaDe,
    VistaProyectos,
    VistaCuadrado,
)

urlpatterns = [
    path("", VistaPaginaInicio.as_view(), name="inicio"),
    path("acerca_de/", VistaAcercaDe.as_view(), name="acerca_de"),
    path("proyectos/", VistaProyectos.as_view(), name="proyectos"),
    path("cuadrado/<int:numero>/", VistaCuadrado.as_view(), name="cuadrado"),
]