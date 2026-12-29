"""Límites oficiales de áreas protegidas y humedales urbanos: actualiza zonas.json y areas.json.
Fuente: SIMBIO, Ministerio del Medio Ambiente (arcgis.mma.gob.cl, capas SIMBIO_AP/0 y SIMBIO_HUMEDALES/1), consultado el 29-12-2026 y simplificado.
limites_oficiales.txt: una línea por anillo: OBJECTID, suma de control, y pares x y con lon = x/1e4-72, lat = y/1e4-34.5."""
import json,math
from pathlib import Path
from shapely.geometry import Polygon,MultiPolygon,Point,LineString
from shapely.ops import unary_union
R=Path(__file__).resolve().parent.parent;KX=111.32*math.cos(math.radians(33.55))
km=lambda p:((p[0]+72)*KX,(p[1]+34.5)*111.32);gr=lambda p:(p[0]/KX-72,p[1]/111.32-34.5);G={}
for l in open(R/'herramientas/limites_oficiales.txt'):
    a=list(map(int,l.split()));P=list(zip(a[2::2],a[3::2]));c=0
    for x,y in P:c=(c*31+x*7+y)%9973
    assert c==a[1] or a[1]==0,('suma',a[0])
    G.setdefault(a[0],[]).append(Polygon([km((x/1e4-72,y/1e4-34.5)) for x,y in P]).buffer(0))
M={'Humedal Urbano Río Mapocho':[13136],'Humedal Urbano El Trapiche':[30],'Humedal Urbano Mapocho, El Monte y Talagante':[53],'Santuario Humedal Río Maipo':[3120],'Humedal Urbano Ojos de Mar':[13095],'Reserva Nacional El Yali':[2948],'Área Marina Protegida Las Cruces':[3060],'Santuario Islote Pájaros Niños':[3008],'Santuarios de Tunquén':[3057,3140,3167],'Santuario Los Nogales':[3020],'Santuario Yerba Loca':[3041],'Santuario Laguna El Peral':[3006],'Santuario Quebrada de Córdova':[3091],'Humedal Urbano Río Maipo de Melipilla':[13119],'Humedal Urbano Río Maipo de Isla de Maipo':[503],'Santuario Dunas de La Chépica y Gota de Leche':[3168],'Humedal Urbano Laguna y Estero Cartagena':[7]}
N=[('A','Humedal Urbano Río Maipo de Isla de Maipo','Maipo River Urban Wetland, Isla de Maipo','Pública · 1.773 ha · reconocida en 2023','Public · 1,773 ha · recognized in 2023','Casi todo queda río arriba de la junta y no recibe agua del Mapocho. Solo su tramo final, de unos 6 km, la recibe. No encontré resultados de metales de este humedal.','Almost all of it lies upriver of the junction and gets no Mapocho water. Only its final stretch, about 6 km, does. I found no metal results for this wetland.','https://www.diariooficial.interior.gob.cl/publicaciones/2023/01/30/43464/01/2262861.pdf'),
('A','Humedal Urbano Río Maipo de Melipilla','Maipo River Urban Wetland, Melipilla','Pública · 2.321 ha · reconocida en 2025','Public · 2,321 ha · recognized in 2025','El humedal urbano más grande de Chile cuando se reconoció. Contiene unos 40 km del Maipo que lleva agua del Mapocho. No encontré resultados de metales de este humedal.','The largest urban wetland in Chile when it was recognized. It holds about 40 km of the Maipo that carries Mapocho water. I found no metal results for this wetland.','https://mma.gob.cl/rio-maipo-de-melipilla-ministerio-del-medio-ambiente-declara-el-humedal-urbano-mas-grande-de-chile/'),
('C','Humedal Urbano Laguna y Estero Cartagena','Cartagena Lagoon and Creek Urban Wetland','Pública · Cartagena · 22 ha · reconocida en 2021','Public · Cartagena · 22 ha · recognized in 2021','Una barra de arena separa casi siempre la laguna del mar. Entre sus aves están el cisne coscoroba y el chorlo nevado. La simulación llega cerca el 8 de diciembre. No encontré mediciones.','A sand bar separates the lagoon from the sea most of the time. Its birds include the coscoroba swan and the snowy plover. The simulation gets close on 8 December. I found no measurements.','https://sistemahumedales.mma.gob.cl/OficioHU/DetailsPublico/6'),
('C','Santuario Dunas de La Chépica y Gota de Leche','La Chépica Dunes and Gota de Leche Sanctuary','Santuario · El Tabo · 270 ha · 2024','Sanctuary · El Tabo · 270 ha · 2024','Protege dunas, humedales costeros y la hierba de El Tabo. Tiene 94 plantas que solo viven en Chile. La simulación llega cerca el 8 de diciembre. No encontré mediciones.','It protects dunes, coastal wetlands and the El Tabo milkvetch. It has 94 plants found only in Chile. The simulation gets close on 8 December. I found no measurements.','https://www.diariooficial.interior.gob.cl/publicaciones/2024/02/20/43781/01/2455944.pdf')]
F=json.load(open(R/'areas.json'));A=F['areas'];ya={a['nombre'][0] for a in A}
for c,a,b,t,u,x,y,f in N:
    if a not in ya:A.append(dict(clase=c,p=[0,0],nombre=[a,b],tipo=[t,u],texto=[x,y],fuente=f))
HA={'Humedal Urbano Ojos de Mar':('Pública · San Antonio','Public · San Antonio','18'),'Santuario Laguna El Peral':('Santuario · El Tabo','Sanctuary · El Tabo','39'),'Área Marina Protegida Las Cruces':('Marina · El Tabo','Marine · El Tabo','18')}
for a in A:
    if a['nombre'][0] in HA and ' ha ' not in a['tipo'][0]:
        es,en,h=HA[a['nombre'][0]]
        for i,s in enumerate((es,en)):assert a['tipo'][i].startswith(s);a['tipo'][i]=a['tipo'][i].replace(s,f'{s} · {h} ha',1)
Z=json.load(open(R/'zonas.json'));D=json.load(open(R/'region.json'));U=unary_union([LineString([km(p) for p in l]) for r in D['rios'] if r['c'] in(1,2) for l in r['l']])
rg=lambda g,t:[[[round(v,5) for v in gr(q)] for q in p.simplify(t).exterior.coords] for p in (g.geoms if isinstance(g,MultiPolygon) else [g]) if p.area>.0005]
for a in A:
    n=a['nombre'][0]
    if n not in M:continue
    g=unary_union([p for k in M[n] for p in G[k]]);Z[n]=dict(g=rg(g,.004 if g.area<3 else .03),z=rg(g.buffer(1),.04),of=1)
    if a['p']==[0,0] or g.distance(Point(km(a['p'])))>.3:
        q=U.intersection(g);q=q if not q.is_empty else g;q=max(q.geoms,key=lambda k:k.length) if hasattr(q,'geoms') else q
        q=q.interpolate(.5,normalized=True) if a['clase']=='A' else g.representative_point();a['p']=[round(v,4) for v in gr((q.x,q.y))]
    print(n,round(g.area*100),'ha','· río del derrame dentro:',round(U.intersection(g).length,1),'km',a['p'])
json.dump(F,open(R/'areas.json','w'),ensure_ascii=False,indent=1);json.dump(Z,open(R/'zonas.json','w'),ensure_ascii=False,separators=(',',':'))
