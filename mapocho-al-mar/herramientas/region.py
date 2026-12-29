import json,base64,numpy as np,gzip,struct,sys
from collections import defaultdict
from scipy.ndimage import map_coordinates,gaussian_filter
from shapely.geometry import shape,LineString,Point,MultiLineString,box
from shapely.ops import unary_union
from shapely.prepared import prep
g=json.load(open('r/vaiciant/fuente/datos/geo.json'))
h=np.frombuffer(base64.b64decode(g['hB']),'<u2').reshape(412,620)/10.-100
B=g['B']
def sB(lo,la): # lat rows linear?
    return map_coordinates(h,[(B[3]-la)/(B[3]-B[1])*411,(lo-B[0])/(B[2]-B[0])*619],order=1,mode='nearest')
raw=gzip.open('r/fmirandaa68/datos/dem_maipo_z12_v2.bin.gz').read();n=struct.unpack('<I',raw[:4])[0];m=json.loads(raw[4:4+n]);e=np.frombuffer(raw[4+n:],'<i2').reshape(m['h'],m['w']).astype(float)
Y=lambda la:np.arcsinh(np.tan(np.radians(la)))
def sE(lo,la):
    return map_coordinates(e,[(Y(m['lat0'])-Y(la))/(Y(m['lat0'])-Y(m['lat1']))*(m['h']-1),(lo-m['lon0'])/(m['lon1']-m['lon0'])*(m['w']-1)],order=1,mode='nearest')
D='/usr/local/lib/python3.13/site-packages/itur/data/1511/'
def ld(f):
    z=np.load(D+f);return z[z.files[0]]
la1,lo1,t1=ld('v2_lat.npz'),ld('v2_lon.npz'),ld('v2_topo.npz')
print('itu',t1.shape,la1[0,0],la1[-1,0],lo1[0,0],lo1[0,-1])
def sI(lo,la):
    lo=np.where(lo<lo1.min(),lo+360,lo)
    return map_coordinates(t1.astype(float),[(la-la1[0,0])/(la1[1,0]-la1[0,0]),(lo-lo1[0,0])/(lo1[0,1]-lo1[0,0])],order=1)
for nm,lo,la in [('Santiago',-70.65,-33.44),('Melipilla',-71.21,-33.69),('Farellones',-70.31,-33.35),('SanJoseM',-70.35,-33.64),('Paine',-70.74,-33.81),('Alhue',-71.10,-34.03)]:
    a=lambda f:round(float(f(np.array([lo]),np.array([la]))[0]))
    print(nm,a(sB),a(sE),a(sI))
W,E,S,N=-72.02,-69.76,-34.36,-32.76
nx,ny=480,404
lo,la=np.meshgrid(np.linspace(W,E,nx),np.linspace(N,S,ny))
wb=lambda x,a,b:np.clip((x-a)/(b-a),0,1)
inB=np.minimum.reduce([wb(lo,B[0]-.001,B[0]+.02),wb(-lo,-B[2],-B[2]+.03),wb(la,B[1],B[1]+.04),wb(-la,-B[3],-B[3]+.04)])
inE=np.minimum.reduce([wb(lo,m['lon0'],m['lon0']+.05),wb(-lo,-m['lon1']-.001,-m['lon1']+.0001),wb(la,m['lat1'],m['lat1']+.02),wb(-la,-m['lat0'],-m['lat0']+.02)])
z=sI(lo,la); z=z*(1-inE)+sE(lo,la)*inE; z=z*(1-inB)+sB(lo,la)*inB
print('z',z.min(),z.max(),'cover fina',((inB>.5)|(inE>.5)).mean())
json.dump
with open('out/relieve.json','w') as f: f.write('[\n'+',\n'.join(json.dumps([int(round(v/5)) for v in r],separators=(',',':')) for r in z)+'\n]')
# comunas
d=json.load(open('a13.json'));polys={}
for f in d['features']: polys[f['properties']['Comuna']]=shape(f['geometry']).buffer(0)
RMn=set(polys)
for f in json.load(open('reg5.json'))['features']+json.load(open('reg6.json'))['features']:
    if f['properties']['Provincia']=='San Antonio' or f['properties']['Comuna'] in('Valparaíso','Casablanca','Navidad'):
        G=shape(f['geometry']).buffer(0)
        polys[f['properties']['Comuna']]=max(G.geoms,key=lambda q:q.area) if G.geom_type=='MultiPolygon' else G
A=lambda G:G.area*111.32*111.32*np.cos(np.radians(33.5))
from shapely import coverage_simplify
names=sorted(polys);sm=coverage_simplify([polys[k] for k in names],.0016)
def rings(G):
    ps=[G] if G.geom_type=='Polygon' else [p for p in G.geoms if p.area>1e-5]
    return [[[round(x,4),round(y,4)] for x,y in p.exterior.coords] for p in ps]
RM=unary_union(list(polys.values()));RMb=RM.buffer(.02)
K=111.32*np.cos(np.radians(33.5))
def km(G):
    if G.is_empty: return 0
    ls=[G] if G.geom_type=='LineString' else [q for q in getattr(G,'geoms',[]) if q.geom_type=='LineString']
    return sum(np.hypot(np.diff(np.array(l.coords)[:,0])*K,np.diff(np.array(l.coords)[:,1])*111.32).sum() for l in ls)
# rios
tr=json.load(open('r/miguelcarcamov/data/osm/trazado.json'));T=tr['coords']
main=g['main']
L={'main':LineString(main),'maipo':json.load(open('r/miguelcarcamov/data/osm/maipo.json'))[0]['geojson']}
L['maipo']=shape(L['maipo'])
print('mapocho km',tr['km_mapocho'],'junta',[T[i] for i,k in enumerate(tr['km']) if abs(k-tr['km_mapocho'])<.05][:1])
ij=min(range(len(T)),key=lambda i:abs(tr['km'][i]-tr['km_mapocho']));J=T[ij]
map_=LineString(T[:ij+1]);below=LineString(T[ij:])
i0=min(range(len(main)),key=lambda i:(main[i][0]-T[0][0])**2+(main[i][1]-T[0][1])**2)
sf=LineString(main[:i0+1]+[T[0]])
print('sf km',km(sf),main[i0],T[0])
simp=lambda G,t=.0006:G.simplify(t)
def lines(G,t=.0006):
    G=G.intersection(RMb).simplify(t)
    ls=[G] if G.geom_type=='LineString' else [q for q in G.geoms if q.geom_type=='LineString']
    return [[[round(x,4),round(y,4)] for x,y in l.coords] for l in ls if len(l.coords)>1]
bb=below.buffer(.01);mai_up=L['maipo'].difference(bb)
import re,heapq
R={'sf':dict(n='Estero San Francisco',c=1,l=lines(sf)),'mapocho':dict(n='Río Mapocho',c=1,l=lines(map_)),'maipo2':dict(n='Río Maipo, bajo la junta',c=2,l=lines(below)),'maipo':dict(n='Río Maipo',c=0,l=lines(mai_up))}
R['molina']=dict(n='Río Molina',c=0,l=[[[round(a,4),round(b,4)] for a,b in l] for l in g['other']['Molina']])
ee=e[:e.shape[0]//4*4,:e.shape[1]//4*4].reshape(e.shape[0]//4,4,e.shape[1]//4,4).min((1,3));hh,ww=ee.shape
Yi=lambda y:np.degrees(np.arctan(np.sinh(y)))
def rc(lo,la): return int((Y(m['lat0'])-Y(la))/(Y(m['lat0'])-Y(m['lat1']))*hh),int((lo-m['lon0'])/(m['lon1']-m['lon0'])*ww)
def ll(r,c): return m['lon0']+(c+.5)/ww*(m['lon1']-m['lon0']),float(Yi(Y(m['lat0'])-(r+.5)/hh*(Y(m['lat0'])-Y(m['lat1']))))
r0,c0=rc(-70.40,-33.592);w=ee[r0-4:r0+5,max(0,c0-4):c0+5];a_,b_=np.unravel_index(w.argmin(),w.shape);r0,c0=r0-4+a_,max(0,c0-4)+b_
par=-np.ones((hh,ww,2),int);seen=np.zeros((hh,ww),bool);H_=[(ee[r0,c0],0,r0,c0)];seen[r0,c0]=1;kk=0
while H_:
    v,_,r,c=heapq.heappop(H_)
    for dr in(-1,0,1):
        for dc in(-1,0,1):
            q=(r+dr,c+dc)
            if 0<=q[0]<hh and 0<=q[1]<ww and not seen[q]: seen[q]=1;kk+=1;par[q]=(r,c);heapq.heappush(H_,(max(v,ee[q]),kk,*q))
for nm,lab,hd in [('Colorado','Río Colorado',(-69.822,-33.305)),('Yeso','Río Yeso',(-69.933,-33.545)),('Volcán','Río Volcán',(-69.932,-33.928))]:
    r,c=rc(*hd);pts=[]
    while r>=0: pts.append(ll(r,c));r,c=par[r,c]
    G=LineString(pts).difference(L['maipo'].buffer(.006));G=max(G.geoms,key=lambda q:q.length) if G.geom_type!='LineString' else G
    R[nm]=dict(n=lab,c=0,l=lines(G,.002));print(nm,round(km(G)),pts[-1])
# canales
r1=json.load(open('r/miguelcarcamov/panel/analisis/data/red_cnr.json'));r2=json.load(open('r/miguelcarcamov/panel/analisis/data/red_adicional.json'))
def grp(x,first):
    q=x['rio']
    if first: return 'mapocho' if q in('Mapocho','San Francisco') else 'bajo'
    if q.startswith('Río Maipo') : return 'maipo'
    return 'otros'
ex=defaultdict(lambda:defaultdict(float));nmc=defaultdict(lambda:defaultdict(float));CL=defaultdict(list);tot=defaultdict(float);oth=defaultdict(lambda:defaultdict(float))
pp={k:prep(v) for k,v in polys.items()}
for first,RR in((1,r1),(0,r2)):
    for x in RR:
        k=grp(x,first)
        if k=='bajo' and max(q[0] for t in x['trazos'] for q in t)>-70.8: k='maipo'
        for t in x['trazos']:
            if len(t)<2: continue
            l=LineString(t);tot[k]+=km(l)
            if RMb.intersects(l): CL[k]+=[(x['nombre'],q) for q in lines(l,.0012 if k in('mapocho','bajo') else .002)]
            for c in polys:
                if pp[c].intersects(l):
                    v=km(l.intersection(polys[c]));ex[c][k]+=v
                    if k in('mapocho','bajo'): nmc[c][re.sub(r'^D\. ','',x['nombre'])]+=v
                    if k=='otros': oth[c][x['rio']]+=v
print('tot',dict(tot))
out=[]
for c,G in zip(names,sm):
    P=polys[c];near=P.buffer(.0022)
    rk=dict(sf=km(sf.intersection(near)),map=km(map_.intersection(near)),bajo=km(below.intersection(near)),maipo=km(mai_up.intersection(near)))
    p=P.representative_point();ce=P.centroid;ce=ce if P.contains(ce) else p
    o=dict(n=c,g=rings(G),p=[round(ce.x,4),round(ce.y,4)],a=round(A(P),1),r={k:round(v,1) for k,v in rk.items() if v>.4},k={k:round(v,1) for k,v in ex[c].items() if v>=.5},cn=[k for k,v in sorted(nmc[c].items(),key=lambda t:-t[1]) if v>=1][:5],ot=[k for k,v in sorted(oth[c].items(),key=lambda t:-t[1]) if v>=2][:3])
    out.append(o);print(c,o['a'],o['r'],o['k'],o['cn'],o['ot'])
bk=[dict(n=x['nombre'],p=[x['lon'],x['lat']],r=x['rio']) for x in r1 if x['tipo']=='Directo' and x['lon'] and x['rio']!='San Francisco']

CL_={'A':['Lo Barnechea','Vitacura','Las Condes'],'B':['Pudahuel','Maipú','Padre Hurtado','Peñaflor','Talagante','El Monte'],'C':['Providencia','Recoleta','Independencia','Santiago','Renca','Quinta Normal','Cerro Navia'],'D':['Curacaví','María Pinto','Melipilla'],'G':['San Antonio','Santo Domingo'],'E':['Huechuraba','La Reina','Isla de Maipo','San Pedro','Cartagena','El Tabo','El Quisco','Algarrobo','Casablanca','Valparaíso','Navidad']}
red='Cerro Navia,Conchalí,El Bosque,Huechuraba,Independencia,La Cisterna,La Florida,La Granja,La Pintana,La Reina,Lo Espejo,Lo Prado,Macul,Ñuñoa,Pedro Aguirre Cerda,Peñalolén,Providencia,Pudahuel,Puente Alto,Quilicura,Quinta Normal,Recoleta,Renca,San Bernardo,San Joaquín,San Miguel,San Ramón,Santiago'.split(',')
agr={'El Monte':21,'Talagante':18,'Peñaflor':14,'Maipú':10,'Padre Hurtado':9,'Pudahuel':8}
for o in out:
    c=o['n'];o['c']=next((k for k,v in CL_.items() if c in v),'F')
    o['w']='mapocho' if o['c']=='A' else 'pozos' if c in('Maipú','Cerrillos') else 'mixta' if c=='Estación Central' else 'maipo' if c in red else 'local'
    if c in agr:o['agr']=agr[c]
    o['rm']=int(c in RMn)
    if o['c']=='F':o['c']='R'
from collections import Counter
print(Counter(o['c'] for o in out),Counter(o['w'] for o in out),len(red))
print([(o['n'],o['k']) for o in out if o['n'] in('Puente Alto','La Pintana','El Monte','Isla de Maipo')])
COS=json.load(open('r/miguelcarcamov/data/mar/costa.json'))
from shapely.geometry import Polygon
cp=Polygon(COS['puntos']).buffer(0);print('costa',cp.bounds,cp.area)
cp=cp.intersection(box(-74.4,-35.6,-69.2,-31.9)).simplify(.004);cg=[cp] if cp.geom_type=='Polygon' else list(cp.geoms)
dat=dict(box=[W,S,E,N],nx=nx,ny=ny,rios=list(R.values()),canales={k:[q for _,q in v] for k,v in CL.items()},tomas=[dict(n=x['nombre'],p=[x['lon'],x['lat']],r=x['rio']) for x in r1 if x['tipo']=='Directo' and x['lon'] and x['rio']!='San Francisco'],junta=J,mina=main[0],costa=[[[round(x,3),round(y,3)] for x,y in q.exterior.coords] for q in cg],mar=json.load(open('mar.json')))
J_=lambda v:json.dumps(v,ensure_ascii=False,separators=(',',':'),default=float)
with open('out/region.json','w') as f: f.write('{'+',\n'.join('"%s":%s'%(k,J_(v)) for k,v in dat.items())+',\n"comunas":[\n'+',\n'.join(map(J_,out))+'\n]}')
json.load(open('out/region.json'))
