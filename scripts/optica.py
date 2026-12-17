"""Trazado en una sección equilátera, con aire de índice unidad."""
import json
from math import asin, sin, radians, degrees
from pathlib import Path

ONDAS = (650, 610, 580, 540, 490, 450, 400)
A, B = 1.5046, 0.00420

def snell(i, n1, n2):
    """Devuelve el ángulo transmitido en radianes para incidencia i e índices n1 y n2. La reflexión total produce ValueError."""
    return asin(n1*sin(i)/n2)

def traza(i, onda):
    """Recibe incidencia en radianes y longitud en μm. Devuelve refracción interna y desviación total en radianes."""
    n = A + B / onda**2
    r = asin(sin(i) / n)
    e = asin(n * sin(radians(60) - r))
    return r, i + e - radians(60)

def medidas(i):
    """Para incidencia i en grados devuelve desviaciones por nm y apertura en grados, sin redondear."""
    d = {w: degrees(traza(radians(i), w/1000)[1]) for w in ONDAS}
    return dict(incidencia_deg=i, desviacion_deg=d, apertura_deg=d[400]-d[650])

if __name__ == '__main__':
    Path('resultados/optica.json').write_text(json.dumps([medidas(i) for i in (40,50,65)], indent=2)+'\n')
