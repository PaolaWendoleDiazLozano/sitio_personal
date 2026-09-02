
from django.test import SimpleTestCase

# Create your tests here.
class PruebasPaginaInicio(SimpleTestCase):
    def test_url_existe_en_ubicacion_correcta(self):#equivale a dist
        respuesta = self.client.get('/')
        self.assertEqual(respuesta.status_code, 200)

class PruebasPaginaAcercade(SimpleTestCase):
     def test_url_existe_en_ubicacion_correcta(self):
         respuesta = self.client.get('/acercade/')
         self.assertEqual(respuesta.status_code, 200)
    
