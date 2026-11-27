from django.shortcuts import render
from django.views.generic import TemplateView  # nuevo
from django.http import HttpResponse


# Create your views here.
def vista_pagina_inicio(request):
    return HttpResponse('Pagina Inicio')


def vista_pagina_acercade(request):
    contexto = {
        "habilidades": ["Python", "Django", "Git"],
        "mensaje": "GRACIAS por VISITAR mi sitio.",
    }
    return render(request, 'paginas/inicio.html', contexto)


def vista_pagina_acerca_de(request):
    contexto = {
        "nombre": "Ana",
        "edad": 20,
    }
    return render(request, "acerca_de.html", contexto)


def vista_pagina_saludo(request, nombre):
    return HttpResponse(f"<h1>¡Hola, {nombre.capitalize()}!</h1>")