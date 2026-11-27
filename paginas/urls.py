from django.urls import path
from .views import vista_pagina_inicio, vista_pagina_acerca_de, vista_pagina_saludo

urlpatterns = [
    path('', vista_pagina_inicio, name='inicio'),
    path('acerca_de/', vista_pagina_acerca_de, name='acerca_de'),
    path('saludo/<str:nombre>/', vista_pagina_saludo, name='saludo'),
]