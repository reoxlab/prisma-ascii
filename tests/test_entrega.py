"""Comprobaciones del archivo codificado y de los datos publicados."""
import json
from pathlib import Path
import subprocess
from scripts.optica import medidas

def test_video():
    """Sin argumentos ni retorno. Verifica pistas, dimensiones, frecuencia y duración a partir del contenedor."""
    info=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json','prisma-ascii-9x16-v100.mp4']))
    v,a=info['streams']
    assert (v['codec_name'],v['width'],v['height'],v['avg_frame_rate'],v['nb_frames'])==('h264',1080,1920,'30/1','1350')
    assert a['codec_name']=='aac'
    assert float(v['duration'])==float(a['duration'])==45

def test_contador():
    """Sin argumentos ni retorno. Comprueba que solo la tarjeta de cierre carece de caracteres del prisma."""
    datos=json.loads(Path('resultados/caracteres.json').read_text())
    assert len(datos)==1350
    assert min(datos[:1260])>0
    assert datos[1260:]==[0]*90

def test_datos():
    """Sin argumentos ni retorno. Compara el archivo de resultados con un cálculo nuevo para cada incidencia."""
    assert json.loads(Path('resultados/optica.json').read_text())==json.loads(json.dumps([medidas(i) for i in (40,50,65)]))

def test_x():
    """Sin argumentos ni retorno. Cuenta también los saltos de línea del borrador para X."""
    s=Path('prisma-ascii-texto-publicacion.md').read_text().split('## X\n')[1].split('##')[0].strip()
    assert 0<len(s)<=280
