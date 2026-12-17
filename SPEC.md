# SPEC — prisma-ascii (vídeo Reox Lab)

Aprobado por Francisco el 2026-12-14 19:26 («Quiero este en reoxlab lo
mejor posible, ya sabes hecho con python» + «Y en español»). Publicación:
lunes 19 de abril de 2027, 19:00 CST, 5 redes. FB/YT se programan el
lunes 22 de marzo de 2027 19:00; X el 22 de marzo 19:15. TikTok en tanda
posterior.

## Idea

El prisma triangular que separa la luz blanca en arcoíris, renderizado
en 3D con caracteres ASCII y girando, hecho en Python. La mejora sobre
el reel fuente (dwcminh.ascii, Dg5rLovTugy): la dispersión no se dibuja,
se calcula. Ley de Snell en las dos caras del prisma con el índice de
refracción del vidrio dependiente de la longitud de onda (ecuación de
Cauchy), así que el abanico de colores y su apertura son física medida,
no adorno.

## Modelo

- Python + NumPy en Magi. Nube de puntos del prisma triangular 3D,
  proyección con sombreado por profundidad, caracteres ASCII según
  brillo (rampa de densidad), rotación continua sobre el eje vertical.
- Óptica: prisma equilátero de vidrio crown, n(λ) por Cauchy
  (A y B de vidrio BK7 o crown genérico, declarados en README); trazado
  del rayo central para 6–7 longitudes de onda visibles (380–750 nm)
  con Snell en ambas caras; desviación δ(λ) medida.
- Cifras a medir y publicar: desviación del rojo (650 nm) y del violeta
  (400 nm), apertura del abanico δ_violeta − δ_rojo en grados, número de
  caracteres del render. Prohibido copiar cifras del reel.
- HUD en pantalla: ángulo de giro y contador de caracteres, como el
  original pero en español («caracteres», no «letters»).
- Declarar: óptica geométrica, sin difracción ni absorción; el haz se
  dibuja en el plano de la pantalla mientras el prisma gira (licencia
  visual declarada en README).
- Sin clip de patinadoras. Audio del archivo: música CC0 propia (Threads,
  YouTube, X y TikTok salen con ese audio).
- **Decisión de Francisco 2026-12-14 19:32, tras aviso de riesgo:** en
  Instagram y Facebook se añade la canción de Pink Floyd desde la
  biblioteca de Meta al momento de publicar (fragmento equivalente al del
  reel fuente, a identificar al publicar). Riesgo asumido: la biblioteca
  con licencia de Meta es para uso personal/no comercial y el dueño de
  los derechos puede silenciar o bloquear el vídeo en esas redes. Si la
  canción no está disponible en la biblioteca para la cuenta, se publica
  con el audio CC0 del archivo y se avisa a Francisco.

## Vídeo (esqueleto maestro §2.3)

- 45,0 s, 1080×1920, 30 fps, español, unidades SI, audio CC0 propio.
- Logo v2 en cabecera; pastilla «Simulado con Python».
- 0–3 s: prisma ASCII girando con el abanico + «Un prisma, hecho de letras».
- 3–10 s: haz blanco entrando, prisma de frente, sin dispersión aún.
- 10–20 s: se enciende la dispersión calculada, nace el abanico.
- 20–24 s: fragmento de código clave (Snell + Cauchy, 1–6 líneas).
- 24–36 s: contraste ángulo de incidencia chico contra grande, misma escala.
- 36–42 s: veredicto con la apertura medida del abanico.
- 42–45 s: tarjeta de suscripción.
- Sin leyenda de crédito al autor; la fuente queda solo en este SPEC/README.

## Verificación

Tests en verde (Snell contra valores conocidos, desviación mínima del
prisma equilátero), HEAD = origin/dev, árbol limpio, MD5 máquina↔VM
idéntico, fotogramas leídos, cifras reproducibles. Repos Gitea
fpena/prisma-ascii + GitHub reoxlab/prisma-ascii cuando llegue su turno,
cada uno con su sí tras su aviso. Crons solo tras verificar y con textos
aprobados por Francisco.
