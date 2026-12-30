"""Compara el mapa con fuentes oficiales y escribe fiabilidad.json (lo muestra el mapa 2D):
1) altura del relieve frente a la altitud que la Dirección General de Aguas (DGA) declara para sus estaciones;
2) trazado del río frente a la red hidrográfica oficial; 3) deformación por la proyección usada en el 3D.
También dibuja claro.jpg, el relieve claro del mapa 2D, ya en proyección Web Mercator.
Uso: python3 herramientas/fiabilidad.py estaciones_dga.geojson red_hidrica.geojson   (necesita numpy, scipy, shapely y Pillow)
Los geojson salen de https://github.com/Saryace/mapocho-maipo-data (licencia MIT)"""
import json,math,pathlib,sys
import numpy as np
from scipy.ndimage import map_coordinates,gaussian_filter
from shapely.geometry import Point,LineString
from shapely.ops import unary_union
from PIL import Image,ImageDraw
R=pathlib.Path(__file__).resolve().parent.parent;L=lambda f:json.loads((R/f).read_text('utf8'))
G=L('region.json');H=np.array(L('relieve.json'))*5.;b=G['box'];ny,nx=H.shape
def alto(lo,la):  # igual que hAt en mapa.js
    u=min(nx-1.001,max(0,(lo-b[0])/(b[2]-b[0])*(nx-1)));v=min(ny-1.001,max(0,(b[3]-la)/(b[3]-b[1])*(ny-1)));i,j=int(u),int(v);a,c=u-i,v-j
    return (H[j,i]*(1-a)+H[j,i+1]*a)*(1-c)+(H[j+1,i]*(1-a)+H[j+1,i+1]*a)*c
S={}
for f in json.load(open(sys.argv[1],encoding='utf8'))['features']:
    p=f['properties'];lo,la=f['geometry']['coordinates']
    if p['altitud_m'] and b[0]<lo<b[2] and b[1]<la<b[3]: S[p['codigo_bna']]=[round(lo,4),round(la,4),round(p['altitud_m']),round(alto(lo,la)),p['nombre']]
# El relieve es fino solo en dos bloques (oeste, sur, este, norte); fuera de ellos viene de un modelo mundial mucho más grueso
FINO=[[-71.687,-33.918,-70.452,-33.04],[-70.452,-34.36,-69.76,-32.96]];den=lambda s:any(z[0]<s[0]<=z[2] and z[1]<s[1]<z[3] for z in FINO)
def res(t): e=np.array([abs(s[3]-s[2]) for s in t]);return {'n':len(e),'mediana':round(float(np.median(e))),'p75':round(float(np.percentile(e,75))),'p90':round(float(np.percentile(e,90)))}
V=[s for s in S.values() if den(s) and s[0]<=-70.452];A=[s for s in S.values() if den(s) and s[0]>-70.452];O=[s for s in S.values() if not den(s)]
KX=111320*math.cos(math.radians(33.55));m=lambda p:(p[0]*KX,p[1]*110930);N=json.load(open(sys.argv[2],encoding='utf8'))['features']
of=unary_union([LineString([m(p) for p in l]) for f in N if f['properties']['nombre'] in('Río Mapocho','Río Maipo') for l in([f['geometry']['coordinates']] if f['geometry']['type']=='LineString' else f['geometry']['coordinates'])])
ej={}
for r in G['rios']:
    if r['n'] in('Río Mapocho','Río Maipo, bajo la junta'):
        q=[of.distance(l.interpolate(s)) for l in(LineString([m(p) for p in x]) for x in r['l']) for s in np.arange(0,l.length,100)];ej[r['n']]=[len(q),round(float(np.median(q))),round(float(np.percentile(q,95)))]
def km(a,c):
    p,q=math.radians(a[1]),math.radians(c[1]);h=math.sin((q-p)/2)**2+math.cos(p)*math.cos(q)*math.sin(math.radians(c[0]-a[0])/2)**2;return 2*6371.0088*math.asin(h**.5)
largo=sum(km(l[i],l[i+1]) for r in G['rios'] if r['c'] in(1,2) for l in r['l'] for i in range(len(l)-1))
defo=max(abs(math.cos(math.radians(x))/math.cos(math.radians(33.55))-1)*100 for x in(b[1],b[3]))
F={'corte':'2026-12-30','fuente':'https://github.com/Saryace/mapocho-maipo-data','fino':FINO,'altura':{'valle':res(V),'andes':res(A),'fuera':res(O)},
'celda_m':round((b[3]-b[1])*110930/ny),'eje':ej,'largo_km':round(largo),'deformacion_pct':round(defo,1),'estaciones':sorted(S.values())}
(R/'fiabilidad.json').write_text(json.dumps(F,ensure_ascii=False,separators=(',',':')),'utf8');print({k:v for k,v in F.items() if k!='estaciones'})
# relieve claro
W=2400;my=lambda la:math.asinh(math.tan(math.radians(la)));y1,y0=my(b[3]),my(b[1]);HT=round(W*(y1-y0)/math.radians(b[2]-b[0]))
la=np.degrees(np.arctan(np.sinh(np.linspace(y1,y0,HT))));v=(b[3]-la)/(b[3]-b[1])*(ny-1);u=np.linspace(0,nx-1,W);VV,UU=np.meshgrid(v,u,indexing='ij')
Z=map_coordinates(H,[VV,UU],order=3,mode='nearest');Z=gaussian_filter(Z,1.6);c=(b[2]-b[0])*KX/W;gy,gx=np.gradient(Z,c);k=2.2
sl=np.arctan(k*np.hypot(gx,gy));az=np.arctan2(gy,-gx);luz=np.clip(np.cos(math.radians(45))*np.cos(sl)+np.sin(math.radians(45))*np.sin(sl)*np.cos(math.radians(135)-az),0,1)
P=np.array([[0,232,239,226],[300,240,241,229],[800,245,240,226],[1600,239,229,211],[2600,229,219,205],[3600,240,237,233],[6500,255,255,255]],float)
C=np.stack([np.interp(Z,P[:,0],P[:,i]) for i in(1,2,3)],-1)*(.62+.54*luz)[...,None]
ln=b[0]+(b[2]-b[0])*np.linspace(0,1,W);mk=np.zeros(Z.shape)
for z in FINO: mk=np.maximum(mk,((la>z[1])&(la<z[3]))[:,None]*((ln>z[0])&(ln<z[2]))[None,:]*1.)
mk=np.clip(gaussian_filter(mk,16)*2-.9,0,1)[...,None];C=C*mk+np.array([241,240,232])*(1-mk)
co=G['costa'][0];im=Image.new('L',(W,HT));ImageDraw.Draw(im).polygon([((x-b[0])/(b[2]-b[0])*W,(y1-my(y))/(y1-y0)*HT) for x,y in co+[[-73,co[-1][1]],[-73,co[0][1]]]],fill=255)
mar=gaussian_filter(np.asarray(im)/255.,1.0)[...,None];C=C*(1-mar)+np.array([190,215,230])*mar
Image.fromarray(np.clip(C,0,255).astype('uint8')).save(R/'claro.jpg',quality=82,optimize=True,progressive=True);print('claro.jpg',W,HT)
