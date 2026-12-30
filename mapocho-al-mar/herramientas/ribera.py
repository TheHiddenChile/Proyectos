"""Marca en turismo.json los atractivos ribereños: a unos 150 m de la ribera o en la desembocadura del Maipo.
El mapa tiene el eje del río, no sus riberas. Se usan 175 m desde el eje, que suponen un cauce de unos 50 m de ancho.
Uso: python3 herramientas/ribera.py   (necesita shapely)"""
import json,math,pathlib
from shapely.geometry import Point,LineString
from shapely.ops import unary_union
R=pathlib.Path(__file__).resolve().parent.parent;EJE,BOCA=175,1000
KX=111320*math.cos(math.radians(33.55));m=lambda p:(p[0]*KX,p[1]*111320)
rio=unary_union([LineString([m(p) for p in l]) for r in json.loads((R/'region.json').read_text('utf8'))['rios'] if r['c'] in(1,2) for l in r['l']])
boca=Point(m((-71.6292,-33.6188)));f=R/'turismo.json';T=json.loads(f.read_text('utf8'))
T['ribera']=[a[0] for a in T['atractivos'] if rio.distance(Point(m(a[4:6])))<=EJE or boca.distance(Point(m(a[4:6])))<=BOCA]
f.write_text(json.dumps(T,ensure_ascii=False,indent=0),'utf8');print(len(T['ribera']),'atractivos ribereños')
