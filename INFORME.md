# Verificación de prisma-ascii v1.0.0

Se verificó en Magi el HEAD de producción `09f23efb80b7f3ddc57a9a4f913e4da4b57aca05` en dev. El commit posterior incorpora únicamente este informe. Se ejecutó Graphify localmente y se obtuvieron 7 passed con pytest. El MD5 del vídeo es `0644b16262726225c766963b5b3ce61d`.

## Archivo y sonido

Se obtuvo la siguiente salida de ffprobe para las dos pistas.

```
stream|codec_name=h264|width=1080|height=1920|avg_frame_rate=30/1|duration=45.000000|nb_frames=1350
stream|codec_name=aac|sample_rate=48000|channels=2|avg_frame_rate=0/0|duration=45.000000|nb_frames=2111
```

Se utilizó reoxlab-tema-epica-45s-norm.wav, variante de índice 0, música propia CC0 1.0. En la pista AAC decodificada se midieron −16,3 dB de volumen medio y −0,9 dB de máximo con volumedetect.

## Revisión visual y numérica

Se extrajeron y revisaron los PNG de 0, 6, 22, 30, 39 y 43,5 s. Se comprobó la cabecera inicial, el rayo de referencia, la lectura de las cuatro líneas de código, la separación entre paneles, la desviación del violeta y la tarjeta de suscripción. La portada de 1080 × 1920 conserva la comparación de los 30 s con título propio.

A 50° de incidencia se calcularon 38,46° para 650 nm y 39,89° para 400 nm, con una apertura de 1,43°. En el contraste se obtuvieron 1,84° a 40° y 1,27° a 65°. Se contaron 2578 caracteres al inicio y 1286 a los 30 s. Durante la simulación el conteo varió entre 1092 y 2778.

## Adaptaciones y alcance

Se acortó el título inicial para acompañarlo con la pregunta sobre la apertura. Se usó vidrio crown genérico y se eligieron siete longitudes de onda entre 400 y 650 nm para que los extremos correspondieran al rojo y al violeta solicitados. Se amplió la separación angular por un factor de 18 para distinguir los rayos en pantalla. Las cifras corresponden al modelo sin ampliación. Durante el contraste se muestran simultáneamente las dos aperturas para facilitar la comparación. El giro es visual y se mantiene fija la sección óptica.

Se trabajó únicamente en Magi. La comparación de MD5 con otra máquina queda pendiente por falta de una segunda copia. No se configuró ningún remoto, por lo que queda pendiente comparar con origin/dev. No se hizo push ni se programaron publicaciones. Los textos quedan sujetos a revisión de Francisco.
