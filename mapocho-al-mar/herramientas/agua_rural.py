"""Cruza los sistemas de agua potable rural (Dirección de Obras Hidráulicas) con el recorrido del derrame y escribe agua_rural.json.
La distancia va en línea recta desde el punto del sistema hasta el eje del estero San Francisco, el Mapocho y el Maipo bajo la junta. No indica de dónde sale el agua.
Los resultados se copian a mano desde la plataforma del Ministerio de Salud (tabla MS): si se publica uno nuevo, se agrega ahí.
Uso: python3 herramientas/agua_rural.py ruta/agua_potable_rural.geojson   (necesita shapely)
El geojson sale de https://github.com/Saryace/mapocho-maipo-data (licencia MIT)"""
import json,math,pathlib,sys
from shapely.geometry import Point,LineString
from shapely.ops import unary_union
R=pathlib.Path(__file__).resolve().parent.parent;KM=5;CORTE='2026-12-30'
# código: [manganeso mg/L (máximo de las muestras), bajo el límite de detección, fecha de la última muestra, nitrato mg/L]
MS={'SSR001156':[.02,1,'2026-12-20',17.7],'SSR001947':[.02,1,'2026-12-20',39.6],'SSR001945':[.02,1,'2026-12-20',46.7],'SSR001946':[.02,1,'2026-12-20',55.2],
'SSR001172':[.02,1,'2026-12-20',53.1],'SSR001161':[.02,1,'2026-12-20',54.5],'SSR001801':[.03,0,'2026-12-23',30]}
# Hay una muestra de red en el "sector San Juan" de San Antonio, pero la fuente no dice si es este sistema
DUDA={'SSR001692':['Hay una muestra de red en el sector San Juan, bajo el límite, pero la fuente no dice si es de este sistema.','There is a network sample from the San Juan area, below the limit, but the source does not say whether it is from this system.']}
NOM={'SANTA MARÍANA LA MANRESA':'Santa Mariana La Manresa'}
KX=111320*math.cos(math.radians(33.55));m=lambda p:(p[0]*KX,p[1]*111320);G=json.loads((R/'region.json').read_text('utf8'))
rio=unary_union([LineString([m(p) for p in l]) for r in G['rios'] if r['c'] in(1,2) for l in r['l']])
C={o['n'].upper():o['n'] for o in G['comunas']}
def tit(s):
    t=' '.join(w if i and w in('de','del','y') else w.capitalize() for i,w in enumerate(s.lower().split()));return t
F=json.loads(pathlib.Path(sys.argv[1]).read_text('utf8'))['features'];L=[]
for f in F:
    q=f['properties'];p=f['geometry']['coordinates'];d=rio.distance(Point(m(p)))/1000
    if d>KM: continue
    x={'cod':q['codigo'],'nombre':NOM.get(q['nombre'],tit(q['nombre'])),'comuna':C[q['comuna']],'p':[round(p[0],5),round(p[1],5)],'km':round(d,1),'arranques':q['arranques'],'personas':q['beneficiarios_estimados']}
    if q['codigo'] in MS: x['mn'],x['bajo'],x['fecha'],x['nitrato']=MS[q['codigo']]
    if q['codigo'] in DUDA: x['nota']=DUDA[q['codigo']]
    L.append(x)
L.sort(key=lambda x:x['km']);assert set(MS)<={x['cod'] for x in L}
json.dump({'corte':CORTE,'km':KM,'total':len(F),'limite_mn':.1,'limite_nitrato':50,'fuente':'https://repositoriodeis.minsal.cl/Publicaciones/vigilancia_calidad_de_aguas.html','fuente_sistemas':'https://github.com/Saryace/mapocho-maipo-data','sistemas':L},open(R/'agua_rural.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
s=[x for x in L if 'mn' not in x];print(len(L),'a menos de',KM,'km;',len(s),'sin resultado;',sum(x['personas'] for x in s),'personas estimadas')
