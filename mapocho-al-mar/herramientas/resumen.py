"""Resumen semanal para redes: una imagen y borradores de texto, desde datos.json y cambios.json. Necesita Pillow.
Uso: python3 herramientas/resumen.py CARPETA_DE_SALIDA. No publica nada: los borradores los aprueba el autor."""
import json,re,sys
from datetime import date,timedelta
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
R=Path(__file__).resolve().parents[1];O=Path(sys.argv[1]);O.mkdir(parents=True,exist_ok=True)
J=lambda f:json.loads((R/f).read_text('utf8'));d,c,z,co=map(J,('datos.json','cambios.json','vacios.json','compromisos.json'))
S={date.fromisoformat(k):v for k,v in d['san_enrique'].items()};u=max(S);v=S[u];ini=u-timedelta(6);MES='enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre'.split()
fe=lambda x:f'{x.day} de {MES[x.month-1]}';num=lambda x,n=3:(f'{x:.{n}f}'.rstrip('0').rstrip('.') if x>=1 else f'{x:.{n}f}').replace('.',',');x=v/.2
veces='bajo la norma de riego' if x<1 else 'en el límite de la norma de riego' if x<1.05 else 'casi el doble de la norma de riego' if 1.85<=x<2 else f"{num(round(x,1),1)} veces la norma de riego"
ant=max((k for k in S if k<=u-timedelta(5)),default=None);pt=date.fromisoformat(d['puntual_desde'])
# solo se compara con una lectura del mismo tipo: antes de puntual_desde eran máximos del día
comp=[k for k in sorted(S) if u-timedelta(8)<=k<u and (k>=pt)==(u>=pt)];a=comp[0] if comp else None
cambio='' if a is None else f"El {fe(a)} marcaba {num(S[a],2)}."
P=sum(z['textos'][i][0]=='P' for q in z['comunas'].values() for i in q.values());N=sum(len(q) for q in z['comunas'].values())
pend=sum(q['estado']=='P' for q in co['compromisos']);nov=[q for q in sorted(c['cambios'],key=lambda q:q['fecha'],reverse=True) if date.fromisoformat(q['fecha'])>=ini and not re.search(r'^Manganeso en San Enrique|fuentes',q['titulo'][0])][:3]
W,H=1080,1350;im=Image.new('RGB',(W,H),'#26282a');g=ImageDraw.Draw(im)
F=lambda p,s:ImageFont.truetype(str(R/f'herramientas/fuentes/Montserrat-{p}.ttf'),s)
def par(t,y,f,col,l,mw=W-144,n=9):
    r='';out=[]
    for w in t.split():
        if g.textlength(r+w,font=f)>mw: out.append(r.strip());r=''
        r+=w+' '
    out.append(r.strip())
    for q in out[:n]: g.text((72,y),q,font=f,fill=col);y+=l
    return y
g.text((72,70),'Mapocho al Mar',font=F(800,38),fill='#25f59a');g.text((72,120),'Semana del '+(str(ini.day) if ini.month==u.month else fe(ini))+f' al {fe(u)}',font=F(400,34),fill='#dedede')
y=par('Así viene el río',190,F(800,92),'#fff',96)
g.text((72,y+24),f'{num(v)} mg/L',font=F(800,112),fill='#fff');y+=156
y=par(f'de manganeso en San Enrique, el {fe(u)}: {veces}. {cambio}',y,F(400,38),'#dedede',50)
D=[u-timedelta(6-i) for i in range(7)];y0=y+290;mx=max([S.get(k,0) for k in D]+[.4]);bw=(W-144-6*18)/7
import math
al=lambda q:max(8,(math.log10(max(q,.05))+1.31)/(math.log10(mx)+1.31)*190)
for i,k in enumerate(D):
    X=72+i*(bw+18)
    if k in S:
        h=al(S[k]);g.rounded_rectangle((X,y0-h,X+bw,y0),12,fill='#25f59a' if k<pt else '#8df2c4');t=num(S[k],2);g.text((X+bw/2,y0-h-34),t,font=F(800,27),fill='#fff',anchor='mt')
    g.text((X+bw/2,y0+14),f'{k.day} {MES[k.month-1][:3]}',font=F(400,26),fill='#dedede',anchor='mt')
yn=y0-al(.2)
for X in range(72,W-72,26): g.line((X,yn,X+14,yn),fill='#fff',width=3)
y=y0+58;y=par('Línea punteada: norma de riego, 0,2 mg/L. Alturas comprimidas.'+(' Barras oscuras: máximo del día; claras: una medición.' if D[0]<pt<=u else ''),y,F(400,25),'#bdbfc1',33)+16
for q in [f'Resultados públicos por comuna: {P} de {N} esperados.',f'Pedidos y anuncios sin respuesta encontrada: {pend}.']:
    g.ellipse((72,y+13,88,y+29),fill='#ff9b42');g.text((104,y),q,font=F(400,34),fill='#fff');y+=50
g.text((72,H-112),'thehiddenchile.github.io/Proyectos/mapocho-al-mar',font=F(800,32),fill='#fff');g.text((72,H-68),'Fuente: Aguas Andinas, en el Reporte Mapocho. Agua de río, no de la llave.',font=F(400,25),fill='#bdbfc1')
assert y<H-120,'el texto no cabe';im.save(O/'resumen-semanal.png',optimize=True)
L=[f'El {fe(u)}, el manganeso del Mapocho en San Enrique marcó {num(v)} mg/L: {veces}. {cambio}'.strip()]
nv=''.join(f"\n• {q['titulo'][0]}: {q['texto'][0]}" for q in nov)
(O/'borradores.md').write_text(f"""# Borradores para revisar. No están publicados.

## LinkedIn

¿Cómo va el Mapocho después del derrame de Los Bronces?

{L[0]} Es agua de río sin tratar, no la de la llave.
{chr(10)+'Lo nuevo de estos días:'+nv+chr(10) if nv else ''}
Lo que falta también importa: encontré {P} de {N} resultados que esperaríamos ver por comuna, y {pend} pedidos o anuncios públicos siguen sin una respuesta que haya podido encontrar.

Mapocho al Mar reúne estos datos con su fuente, desde los Andes hasta el Pacífico. Es un aporte de The Hidden Chile, no una fuente oficial.

https://thehiddenchile.github.io/Proyectos/mapocho-al-mar/

## Instagram

El Mapocho esta semana: {num(v)} mg/L de manganeso el {fe(u)}, {veces}. {cambio}

Busca tu comuna en el mapa: enlace en el perfil. Es agua de río, no de la llave.

#Mapocho #RíoMaipo #Agua #Chile

## Texto alternativo de la imagen

Gráfico con el manganeso diario en San Enrique entre el {fe(ini)} y el {fe(u)}. El último valor es {num(v)} mg/L, {veces}.
""",'utf8');print('listo',u,num(v),veces,'|',cambio)
