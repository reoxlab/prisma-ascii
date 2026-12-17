# Prisma ASCII · Reox Lab v1.0.0

Se calculó la desviación de siete rayos en una sección equilátera de vidrio crown genérico rodeado de aire. Se representó el sólido con caracteres del código ASCII (American Standard Code for Information Interchange). El contador indica el número de celdas ocupadas por el prisma antes de superponer los rayos. En la comparación se suman las dos vistas.

## Modelo óptico

Se adoptó la aproximación de Cauchy de dos términos, n = A + B/λ², donde n es el índice de refracción, λ es la longitud de onda en micrómetros, A = 1,5046 y B = 0,00420 μm². Son parámetros de modelo para un vidrio tipo crown. Queda pendiente la validación experimental contra una muestra específica. Se tomó un índice de 1 para el aire.

Se aplicó la ley de Snell en las dos caras. Se obtiene r = arcsen(sen i / n), donde i es la incidencia respecto a la normal de entrada y r es el ángulo refractado. En la salida se obtiene e = arcsen[n sen(60° − r)], donde e se mide respecto a la normal exterior. La desviación resulta δ = i + e − 60°, donde 60° es el ángulo del prisma. En el código se utilizan radianes.

Se trazaron rayos de 650, 610, 580, 540, 490, 450 y 400 nm. La tabla 1 muestra la diferencia entre las desviaciones extremas, calculada antes del redondeo.

**Tabla 1. Desviación y apertura en grados**

| Incidencia | Rojo (650 nm) | Violeta (400 nm) | Apertura |
|---:|---:|---:|---:|
| 40 | 40,03 | 41,86 | 1,84 |
| 50 | 38,46 | 39,89 | 1,43 |
| 65 | 41,71 | 42,97 | 1,27 |

En la tabla 1 se observa que la apertura disminuye entre los tres casos muestreados, mientras que la desviación de cada extremo pasa por un mínimo. Se verificó la solución simétrica con incidencia y emergencia iguales, para la cual los ángulos internos miden 30°. Se comprobó también que la desviación aumenta al variar la incidencia en ±0,01 rad alrededor del mínimo.

## Representación y límites

Se proyectaron las cinco caras de una nube de puntos mediante una rotación vertical y una inclinación fija. Se eligió el carácter de mayor brillo por celda según la profundidad, la cara y la proximidad a las aristas. Se conservan visibles las aristas posteriores. El ángulo de giro corresponde a la vista tridimensional. Los rayos se calcularon en una sección fija de la pantalla, por lo que el giro visual no modifica la incidencia.

Se utilizó óptica geométrica sin absorción ni difracción. Los colores son ilustrativos. Se dibujó en blanco el tramo interno y se amplió 18 veces la diferencia angular respecto al verde de 540 nm a la salida. De 3 a 10 s se muestra únicamente la trayectoria de referencia de 650 nm en blanco. Entre 10 y 12 s se interpola la separación para revelar el espectro. Los puntos móviles indican el sentido de propagación, sin escala temporal física.

## Reproducción en Magi

Se usaron Python 3, NumPy, Pillow, pytest y FFmpeg con libx264 y AAC. Se requieren DejaVu Sans Mono, Montserrat en ~/.fonts/Montserrat-Variable.ttf y el archivo ~/musica-reoxlab/reoxlab-tema-epica-45s-norm.wav. El residuo módulo 3 del MD5 hexadecimal de prisma-ascii es 0. La música propia se distribuye bajo CC0 1.0.

Desde la raíz se ejecutan las siguientes órdenes en el orden indicado.

```sh
mkdir -p frames
python3 scripts/optica.py
python3 scripts/render.py
bash scripts/verificar.sh
```

Se puede generar una vista previa con `python3 scripts/render.py vista`. En resultados/optica.json se guardan los ángulos en grados y en resultados/caracteres.json se registra el conteo por fotograma desde cero. La portada corresponde al fotograma 900 con el título sustituido. Los PNG de comprobación se guardan en frames/. Los textos de publicación quedan sujetos a la revisión de Francisco.
