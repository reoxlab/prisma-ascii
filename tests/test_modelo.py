"""Referencias analíticas independientes del dibujo."""
import unittest
from math import radians, asin, sin
from scripts.optica import snell, traza, medidas, A, B

class Modelo(unittest.TestCase):
    """Comprueba la transmisión y los extremos de desviación."""
    def test_snell(self):
        """Sin argumentos ni retorno. Verifica 30 grados en aire y la trayectoria inversa."""
        self.assertAlmostEqual(snell(radians(30),1,1.5), asin(1/3))
        self.assertAlmostEqual(snell(asin(1/3),1.5,1), radians(30))

    def test_minimo(self):
        """Sin argumentos ni retorno. Comprueba simetría y mínimo local para dos colores."""
        for w in (.4,.65):
            i = asin((A+B/w**2)/2)
            r,d = traza(i,w)
            self.assertAlmostEqual(r,radians(30))
            self.assertAlmostEqual(d,2*i-radians(60))
            for h in (-.01,.01):
                self.assertGreater(traza(i+h,w)[1],d)

    def test_apertura(self):
        """Sin argumentos ni retorno. Comprueba orden espectral y diferencia de extremos."""
        for i in (40,50,65):
            m = medidas(i)
            d = list(m['desviacion_deg'].values())
            self.assertEqual(d,sorted(d))
            self.assertAlmostEqual(m['apertura_deg'],max(d)-min(d))
