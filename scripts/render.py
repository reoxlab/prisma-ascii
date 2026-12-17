"""Render vertical de Reox Lab. Ejecutar desde la raíz."""
from pathlib import Path
from functools import lru_cache
from math import cos, sin, tan, radians, sqrt
import subprocess, hashlib, json, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from optica import medidas, traza, ONDAS

oro='#CCA757'
blanco='#faf8f3'
azul='#a8daf4'
colores=['#ff464c','#ff8737','#ffda52','#50ed91','#39dffc','#5386ff','#bd7bff']
slug='prisma-ascii'
tema=['epica','ambiente','pulso'][int(hashlib.md5(slug.encode()).hexdigest(),16)%3]
audio=Path.home()/f'musica-reoxlab/reoxlab-tema-{tema}-45s-norm.wav'

@lru_cache(None)
def fuente(size,peso):
    """Con tamaño en píxeles y peso tipográfico devuelve la fuente. Peso cero selecciona monoespaciada."""
    if not peso:
        return ImageFont.truetype('DejaVuSansMono.ttf',size)
    f=ImageFont.truetype(str(Path.home()/'.fonts/Montserrat-Variable.ttf'),size)
    f.set_variation_by_axes([peso])
    return f

def texto(x,y,s,size,c=blanco,p=650,a='mm'):
    """Dibuja s en píxeles x,y con tamaño, color, peso y ancla indicados. Sin retorno."""
    draw.text((x,y),s,font=fuente(size,p),fill=c,anchor=a)

def nube():
    """Sin parámetros. Devuelve coordenadas y brillo de las cinco caras y las aristas del prisma unitario."""
    v=np.array([[0,-.577],[-.5,.289],[.5,.289]])
    u,w=np.mgrid[0:1:181j,0:1:181j].reshape(2,-1)
    puntos=[]
    for z in (-.29,.29):
        a,b=u[u+w<=1],w[u+w<=1]
        puntos.append(np.array([.5*(a-b),-.577+.866*(a+b),a*0+z, .4+.23*np.cos(19*a+7*b)**4]))
    for j in range(3):
        x,y=v[j,:,None]*(1-u)+v[(j+1)%3,:,None]*u
        borde=(u==0)|(w==0)|(w==1)
        puntos.append(np.array([x,y,.58*w-.29,np.where(borde,2,.24+.12*j+.20*np.cos(13*w)**6)]))
    return np.hstack(puntos)

X,Y,Z,L=nube()
atlas=[]
for letra in '.:;-+=x*#%@':
    g=Image.new('L',(10,16))
    ImageDraw.Draw(g).text((5,7),letra,font=fuente(16,0),anchor='mm',fill=255)
    atlas.append(np.asarray(g))
atlas=np.array(atlas)

def prisma(cx,cy,s,giro):
    """Proyecta en cx,cy un sólido de lado s en píxeles con giro en grados. Devuelve celdas ASCII visibles."""
    a=radians(giro)
    z=Z*cos(a)-X*sin(a)
    x=X*cos(a)+Z*sin(a)
    y=Y*.98-z*.19
    col=np.rint(x*s/10).astype(int)+50
    fila=np.rint(y*s/16).astype(int)+40
    buf=np.full(8000,-1.)
    np.maximum.at(buf,100*fila+col,L+z*.45)
    f,c=np.where(buf.reshape(80,100)>=0)
    b=np.clip(buf[f*100+c],0,1)
    rgb=np.stack([45+183*b**2,96+156*b,145+110*b],axis=1)
    mask=atlas[(b*10).astype(int)]
    arr=np.zeros((80,100,16,10,4),np.uint8)
    arr[f,c,:,:,:3]=rgb[:,None,None,:]
    arr[f,c,:,:,3]=mask
    layer=Image.fromarray(arr.transpose(0,2,1,3,4).reshape(1280,1000,4))
    im.paste(layer,(cx-505,cy-648),layer)
    return len(b)

def haz(cx,cy,s,i,t,k):
    """Dibuja rayos sobre la sección fija en píxeles con incidencia i en grados, tiempo t en segundos y apertura relativa k. Sin retorno."""
    px,py=cx-s*.26,cy-s*.127
    m=tan(radians(30-i))
    paths=[([(0,py-m*px),(px,py)],'#ffffff')]
    d=medidas(i)['desviacion_deg']
    for w,color in zip(ONDAS,colores):
        r,_=traza(radians(i),w/1000)
        m=tan(radians(30)-r)
        qx=px+(py-cy+.577*s-sqrt(3)*(px-cx))/(sqrt(3)-m)
        qy=py+m*(qx-px)
        ang=30-i+d[540]+18*k*(d[w]-d[540])
        paths.append(([(px,py),(qx,qy)],blanco))
        paths.append(([(qx,qy),(1090,qy+(1090-qx)*tan(radians(ang)))],color if k else blanco))
        if not k:
            break
    glow=Image.new('RGBA',(270,480))
    pen=ImageDraw.Draw(glow)
    for pts,color in paths:
        pen.line([(x/4,y/4) for x,y in pts],color,9)
    glow=glow.filter(ImageFilter.GaussianBlur(5)).resize(im.size)
    im.paste(glow,mask=glow)
    for pts,color in paths:
        draw.line(pts,color,9,joint='curve')
        for (x,y),(xx,yy) in zip(pts,pts[1:]):
            for j in range(3):
                h=(t*.83+j/3)%1
                u,v=x+h*(xx-x),y+h*(yy-y)
                draw.ellipse((u-4,v-4,u+4,v+4),fill='white')

def decimal(n):
    """Recibe un número y devuelve dos decimales con coma."""
    return f'{n:.2f}'.replace('.',',')

base=Image.new('RGB',(1080,1920),'#131315')
im=base
draw=ImageDraw.Draw(im)
for x in range(30,1080,48):
    for y in range(290,1700,48):
        draw.point((x,y),'#586072')
logo=Image.open('logo-reoxlab-v2.png').convert('RGBA').resize((130,130))
base.paste(logo,(324,4),logo)
texto(465,71,'REOX LAB',49,oro,800,'lm')
draw.rounded_rectangle((305,139,775,202),31,fill='#80001E')
texto(540,170,'Simulado con Python',34,blanco,650)
codigo=Path('scripts/optica.py').read_text().split('    n = A')[1].split('\n\n')[0]
lineas=('n = A'+codigo).splitlines()

def cuadro(n,portada=False):
    """Para índice n desde cero prepara el fotograma global y devuelve el contador. Portada sustituye el título."""
    global im,draw
    t=n/30
    im=base.copy()
    draw=ImageDraw.Draw(im)
    if t>=42:
        im.paste('#80001E',(0,0,1080,1920))
        texto(540,620,'REOX LAB',48,oro,800)
        texto(540,842,'¡Suscríbete!',121,oro,850)
        texto(540,984,'Ciencia y tecnología sin humo',54)
        texto(540,1160,'@reoxlab',69,oro)
        return 0
    giro=26*(1-t/3) if t<3 else 12*sin((t-3)*.9) if t<10 else (12*sin(6.3)+19*(t-10))%360
    doble=24<=t<36
    if doble:
        titulo='Un prisma de letras' if portada else '¿Cuál abre más el haz?' if t<27 else 'Dos incidencias'
        texto(540,330,titulo,76,blanco,800)
        total=0
        for y,i in [(790,40),(1300,65)]:
            if i==65:
                im.paste(base.crop((0,988,1080,1500)),(0,988))
            texto(70,y-270,f'Incidencia de {i}°',42,azul,650,'lm')
            if t>=27:
                texto(932,y-270,decimal(medidas(i)['apertura_deg'])+'°',64,oro,800,'rm')
            total+=prisma(460,y,385,giro)
            haz(460,y,385,i,t,1)
        texto(540,419,'Apertura angular ampliada ×18',35,oro)
    else:
        if t<3:
            titulo,sub='Un prisma de letras','¿Cuántos grados se abre el haz?'
        elif t<10:
            titulo,sub='Luz blanca','Se sigue un solo rayo de referencia'
        elif t<15:
            titulo,sub='Siete colores','Cada color se desvía un ángulo distinto'
        elif t<20:
            titulo,sub='El violeta se desvía más','Se compara con el rojo'
        elif t<24:
            titulo,sub='De la luz al ángulo','Cauchy y la ley de Snell'
        else:
            titulo,sub=decimal(medidas(50)['apertura_deg'])+'°','Apertura con incidencia de 50°'
        if 36<=t<40:
            w=650 if t<38 else 400
            titulo=decimal(medidas(50)['desviacion_deg'][w])+'°'
            sub='Desviación del rojo' if w==650 else 'Desviación del violeta'
        texto(540,350,titulo,134 if t>=36 else 73 if len(titulo)<22 else 64,oro if t>=36 else blanco,820)
        texto(540,477,sub,42,blanco if t>=36 else oro,550)
        codigo_activo=20<=t<24
        cy=950 if codigo_activo else 1070
        s=565 if codigo_activo else 775
        total=prisma(475,cy,s,giro)
        k=1 if t<3 else min(1,max(0,(t-10)/2))
        haz(475,cy,s,50,t,k)
        if codigo_activo:
            draw.rounded_rectangle((52,1175,997,1460),24,fill='#20242d')
            for j,line in enumerate(lineas):
                texto(81,1220+59*j,line.strip(),41,azul if j else oro,0,'lm')
        elif k:
            texto(500,1425,'Separación angular ampliada ×18' if k==1 else 'Se amplía la separación angular',35,azul)
    draw.line((76,1500,936,1500),oro,2)
    texto(80,1553,f'Giro {giro%360:03.0f}°',38,oro,0,'lm')
    texto(935,1553,f'{total} caracteres',38,blanco,0,'rm')
    return total

if __name__=='__main__':
    cuadro(900,True)
    im.save(slug+'-portada.png')
    if 'vista' in sys.argv:
        for n in (0,180,660,900,1170,1305):
            cuadro(n)
            im.resize((324,576)).save(f'frames/{n}.png')
    else:
        proc=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-i',str(audio),'-t','45','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',slug+'-9x16-v100.mp4'],stdin=subprocess.PIPE)
        counts=[]
        for n in range(1350):
            counts.append(cuadro(n))
            proc.stdin.write(im.tobytes())
        proc.stdin.close()
        if proc.wait():
            raise RuntimeError('Falló FFmpeg')
        Path('resultados/caracteres.json').write_text(json.dumps(counts)+'\n')
