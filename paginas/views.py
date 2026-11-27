from django.views.generic import TemplateView


class VistaPaginaInicio(TemplateView):
    template_name = "inicio.html"

    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)
        contexto["habilidades"] = ["Python", "Django", "Git"]
        contexto["mensaje"] = "GRACIAS por VISITAR mi sitio."
        return contexto


class VistaAcercaDe(TemplateView):
    template_name = "acerca_de.html"

    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)
        contexto["nombre"] = "Ana"
        contexto["edad"] = 20
        return contexto


class VistaProyectos(TemplateView):
    template_name = "proyectos.html"

    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)
        contexto["proyectos"] = [
            "Sistema de inventario web",
            "API REST para tareas",
            "Dashboard de monitoreo",
        ]
        return contexto


class VistaCuadrado(TemplateView):
    template_name = "cuadrado.html"

    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)
        numero = self.kwargs["numero"]
        contexto["numero"] = numero
        contexto["resultado"] = numero ** 2
        return contexto