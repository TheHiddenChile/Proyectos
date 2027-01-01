"""Revisa datos.json, vacios.json, compromisos.json, reportes.json, areas.json, cambios.json, recuperacion.json y los avisos antes de publicar. Uso: python3 herramientas/validar.py [datos_anterior.json]
Termina con error si algo no calza. Con el archivo anterior, avisa además de todo dato ya publicado que cambió."""
import json,re,sys
from datetime import date,datetime,timedelta,timezone
from pathlib import Path
R=Path(__file__).resolve().parents[1];err=[];avi=[]
d=json.loads((R/'datos.json').read_text('utf8'));hoy=datetime.now(timezone(timedelta(hours=-3))).date()
def dia(x,q):
    try: f=date.fromisoformat(x)
    except Exception: err.append(f'{q}: fecha inválida {x!r}');return None
    if not date(2026,11,24)<=f<=hoy: err.append(f'{q}: fecha fuera de rango {x}')
    return f
corte=dia(d['corte'],'corte')
if (R/'vida.json').exists():
    for i,p in enumerate(json.loads((R/'vida.json').read_text('utf8'))['puntos']):
        if p.get('clase') not in ('T','H','N','G') or not (-72.5<p['p'][0]<-69.5 and -34.5<p['p'][1]<-32.9): err.append(f'vida {i}: clase o ubicación inválida')
        if not p['fuente'].startswith('https://') or any(len(p[k])!=2 or not all(p[k]) for k in ('nombre','tipo','texto')): err.append(f'vida {i}: falta fuente o traducción')
for s in ('los_almendros','san_enrique','dga_los_almendros'):
    ant=None
    for k,v in sorted(d[s].items()):
        f=dia(k,s)
        if isinstance(v,bool) or not isinstance(v,(int,float)) or not 0<v<200: err.append(f'{s} {k}: valor inválido {v!r}');continue
        if f and corte and f>corte: err.append(f'{s} {k}: posterior al corte')
        if ant and not .1<v/ant<10: avi.append(f'{s} {k}: salto grande, {ant} a {v} mg/L. Confirmar con dos fuentes')
        ant=v
for s in ('los_almendros','san_enrique','dga_los_almendros'):
    if not str(d.get('fuentes',{}).get(s,'')).startswith('https://'): err.append(f'{s}: falta fuente https')
for i,e in enumerate(d['eventos']):
    f=dia(e.get('fecha',''),f'evento {i}')
    if f and corte and f>corte: err.append(f'evento {i}: posterior al corte')
    for k in ('es','en'):
        x=e.get(k,'')
        if not 15<=len(x)<=240 or re.search(r'[<>{}]',x): err.append(f'evento {i}: texto {k} vacío, muy largo o con símbolos no permitidos')
    if not str(e.get('fuente','')).startswith('https://'): err.append(f'evento {i}: falta fuente https')
if len(sys.argv)>1:
    a=json.loads(Path(sys.argv[1]).read_text('utf8'))
    for s in ('los_almendros','san_enrique'):
        for k,v in a[s].items():
            if d[s].get(k)!=v: avi.append(f'{s} {k}: cambió un dato publicado, {v} a {d[s].get(k)}')
    if len(d['eventos'])<len(a['eventos']): avi.append('hay menos eventos que antes')
z=json.loads((R/'vacios.json').read_text('utf8'));dia(z['corte'],'vacios')
for i,t in enumerate(z['textos']):
    if t[0] not in 'PVMN': err.append(f'vacios {i}: estado desconocido {t[0]!r}')
    if t[0] in 'PV' and len(t)<4: err.append(f'vacios {i}: un resultado publicado necesita fuente')
    if len(t)>3 and not t[3].startswith('https://'): err.append(f'vacios {i}: fuente sin https')
    for x in t[1:3]:
        if not 15<=len(x)<=320 or re.search(r'[<>{}]',x): err.append(f'vacios {i}: texto vacío, muy largo o con símbolos no permitidos')
for n,c in z['comunas'].items():
    for k,i in c.items():
        if not isinstance(i,int) or not 0<=i<len(z['textos']): err.append(f'vacios {n} {k}: no apunta a un texto')
k=json.loads((R/'compromisos.json').read_text('utf8'));dia(k['corte'],'compromisos')
for i,c in enumerate(k['compromisos']):
    dia(c['fecha'],f'compromiso {i}')
    if c['estado'] not in 'PCL': err.append(f'compromiso {i}: estado desconocido')
    if not c['fuente'].startswith('https://'): err.append(f'compromiso {i}: falta fuente https')
    if any(re.search(r'[<>{}]',x) or not 10<=len(x)<=260 for x in c['titulo']+c['texto']): err.append(f'compromiso {i}: texto vacío, muy largo o con símbolos no permitidos')
for i,c in enumerate(json.loads((R/'reportes.json').read_text('utf8'))['reportes']):
    if not(len(c['p'])==2 and -73<c['p'][0]<-69 and -35<c['p'][1]<-32): err.append(f'reporte {i}: punto fuera del mapa')
    if any(re.search(r'[<>{}]',x) or not 5<=len(x)<=60 for x in c['texto']): err.append(f'reporte {i}: texto vacío, muy largo o con símbolos no permitidos')
for i,a in enumerate(json.loads((R/'areas.json').read_text('utf8'))['areas']):
    if a['clase'] not in 'ABCUD': err.append(f'área {i}: clase desconocida')
    if not a['fuente'].startswith('https://') or not a.get('fuente2','https://').startswith('https://'): err.append(f'área {i}: falta fuente https')
    if any(re.search(r'[<>{}]',x) or not 5<=len(x)<=300 for k in ('nombre','tipo','texto') for x in a[k]): err.append(f'área {i}: texto vacío, muy largo o con símbolos no permitidos')
N={o['n'] for o in json.loads((R/'region.json').read_text('utf8'))['comunas']};ch=json.loads((R/'cambios.json').read_text('utf8'))['cambios']
if len({c['id'] for c in ch})<len(ch): err.append('cambios: hay un id repetido')
for i,c in enumerate(ch):
    dia(c['fecha'],f'cambio {i}')
    if c['comunas']!='*' and (not c['comunas'] or set(c['comunas'])-N): err.append(f'cambio {i}: comuna desconocida')
    if any(re.search(r'[<>{}]',x) or not 10<=len(x)<=260 for x in c['titulo']+c['texto']): err.append(f'cambio {i}: texto vacío, muy largo o con símbolos no permitidos')
    if f"#cambio-{c['id']}<" not in (R/'avisos.xml').read_text('utf8'): err.append(f"cambio {c['id']}: falta en avisos.xml. Corre herramientas/avisos.py")
r=json.loads((R/'recuperacion.json').read_text('utf8'));dia(r['corte'],'recuperacion')
for i,c in enumerate(r['indicadores']):
    if c['estado'] not in 'PCL': err.append(f'indicador {i}: estado desconocido')
    if not c['fuente'].startswith('https://'): err.append(f'indicador {i}: falta fuente https')
    if any(re.search(r'[<>{}]',x) or not 10<=len(x)<=260 for x in c['titulo']+c['texto']): err.append(f'indicador {i}: texto vacío, muy largo o con símbolos no permitidos')
zo=json.loads((R/'zonas.json').read_text('utf8'));noms={a['nombre'][0] for a in json.loads((R/'areas.json').read_text('utf8'))['areas']}
for n in noms^set(zo): err.append(f'zonas.json y areas.json no calzan: {n}')
for n,z in zo.items():
    if any(len(r)<4 or not all(-72.5<x<-69.5 and -34.5<y<-32.5 for x,y in r) for k in 'gz' for r in z[k]): err.append(f'zona {n}: contorno inválido o fuera de la región')
vh=json.loads((R/'visita.json').read_text('utf8'));dia(vh['corte'],'visita')
if (hoy-date.fromisoformat(vh['corte'])).days>2: avi.append('visita.json: la lista de cierres tiene más de dos días')
for i,x in enumerate(vh['lugares']):
    if x['estado'] not in 'ARC': err.append(f'visita {i}: estado desconocido')
    if x['p'] and not(-72.5<x['p'][0]<-69.5 and -34.5<x['p'][1]<-32.5): err.append(f'visita {i}: punto fuera del mapa')
    if not x['fuente'].startswith('https://') or any(re.search(r'[<>{}]',y) or not 5<=len(y)<=260 for k in ('nombre','texto') for y in x[k]): err.append(f'visita {i}: falta fuente o texto fuera de medida')
ar=json.loads((R/'agua_rural.json').read_text('utf8'));dia(ar['corte'],'agua rural')
for x in ar['sistemas']:
    if x['comuna'] not in N or not 0<=x['km']<=ar['km']: err.append(f"agua rural {x['cod']}: comuna o distancia inválida")
    if 'mn' in x:
        dia(x['fecha'],f"agua rural {x['cod']}")
        if x['mn']>ar['limite_mn']: avi.append(f"agua rural {x['nombre']}: manganeso sobre el límite. El texto del módulo dice que todos están bajo él: corregir")
rs=json.loads((R/'resultados.json').read_text('utf8'));dia(rs['corte'],'resultados')
for i,c in enumerate(rs['resultados']):
    if c['muestra']: dia(c['muestra'],f'resultado {i}')
    if c['espera'] and not re.fullmatch(r'202[67]-\d\d-\d\d',c['espera']): err.append(f'resultado {i}: fecha esperada inválida')
    if not c['fuente'].startswith('https://') or any(re.search(r'[<>{}]',x) or not 3<=len(x)<=160 for x in c['que']+c['quien']+(c['nota'] or [])): err.append(f'resultado {i}: texto o fuente inválida')
ca=json.loads((R/'caudal.json').read_text('utf8'))
for f,v in ca['caudal'].items():
    dia(f,'caudal')
    if not 0<v<500: err.append(f'caudal {f}: fuera de rango')
pu=json.loads((R/'pulso.json').read_text('utf8'));dia(pu['corte'],'pulso');s_=pu['sensores']
if not len(s_['ce'])==len(s_['ph'])==len(s_['tu']): err.append('pulso: series de distinto largo')
for k,a,b in (('ce',0,5000),('ph',0,14),('tu',0,20000)):
    if any(v is not None and not a<=v<=b for v in s_[k]): err.append(f'pulso {k}: fuera de rango')
for k in ('mn','cu'):
    h_=pu['historia'][k]
    if h_['n']!=len(h_['muestras']) or h_['max']!=max(x[1] for x in h_['muestras']): err.append(f'pulso {k}: resumen no calza con las muestras')
es=json.loads((R/'esencial.json').read_text('utf8'));dia(es['corte'],'esencial')
for p in es['preguntas']:
    if p['fuente'] and not p['fuente'].startswith('https://') or not all(p.get(k,'https://').startswith('https://') for k in ('fuente2','fuente3')) or any(re.search(r'[<>{}]',x) or not 10<=len(x)<=420 for x in p['pregunta']+p['respuesta']): err.append(f"esencial {p['id']}: texto o fuente inválida")
tu=json.loads((R/'turismo.json').read_text('utf8'))
for n in tu.get('ribera',[]):
    if n not in {a[0] for a in tu['atractivos']}: err.append(f'turismo ribera {n}: no está en la lista')
CIT=json.loads((R/'citas.json').read_text('utf8'));CL={c[0] for c in CIT}|{'OWN'}
for f_ in('textos.js','extras.js','modos.js','mapa.js'):
    for k in re.findall(r'\{c:([A-Z0-9]+)\}',(R/f_).read_text('utf8')):
        if k not in CL: err.append(f'{f_}: cita {k} sin ficha en herramientas/citas.py')
if not tu['fuente'].startswith('https://lineasdebasepublicas.mma.gob.cl/'): err.append('turismo.json: fuente inesperada')
for n,c,k,j,x,y,_ in tu['atractivos']:
    if k not in 'SQ' or j not in 'INRL' or re.search(r'[<>{}]',n+c) or not(-72.3<x<-70.2 and -34.4<y<-32.7): err.append(f'turismo {n}: dato inválido')
ec=json.loads((R/'ecos.json').read_text('utf8'))
for e in ec['eco']:
    if e['nombre'][0] not in ec['zonas'] or len(e['plazos'])!=3 or not all(f[0].startswith('https://') for f in e['fuentes']): err.append(f"ecosistema {e['nombre'][0]}: ficha incompleta")
cn=json.loads((R/'canales.json').read_text('utf8'));dia(cn['corte'],'canales')
for c in cn['canales']:
    if set(c['comunas'])-N: err.append(f"canal {c['canal']}: comuna desconocida")
    for k in ('alto','ultimo'):
        v=c[k]
        if v:
            dia(v[2],f"canal {c['canal']}")
            if v[3] not in cn['fuentes'] or not 0<v[0]<200 or not (v[1] is None or 0<v[1]<200): err.append(f"canal {c['canal']} {k}: valor o fuente inválida")
    if c['ultimo'] and (c['ultimo'][0]>c['alto'][0] or c['ultimo'][2]<c['alto'][2]): err.append(f"canal {c['canal']}: último mayor o anterior al más alto")
for f in cn['fuentes'].values():
    if not f[2].startswith('https://'): err.append('canales: fuente sin https')
pu=json.loads((R/'puntos.json').read_text('utf8'));dia(pu['corte'],'puntos')
for p in pu['puntos']:
    for k in ('alto','ultimo'):
        v=p[k]
        if v is None: continue
        dia(v[1],p['nombre'][0])
        if not 0<v[0]<5000 or v[2] not in pu['fuentes']: err.append(f"punto {p['nombre'][0]}: valor o fuente inválida")
    if p['ultimo'] and p['ultimo'][1]<p['alto'][1]: err.append(f"punto {p['nombre'][0]}: el último es anterior al más alto")
me=json.loads((R/'metales.json').read_text('utf8'));dia(me['corte'],'metales')
for k,o in me['series'].items():
    if k not in me['limites']: err.append(f'metales {k}: falta la norma')
    for f,v in o.items():
        dia(f,f'metales {k}')
        if isinstance(v,bool) or not isinstance(v,(int,float)) or not 0<v<500: err.append(f'metales {k} {f}: valor inválido')
for e in json.loads((R/'especies.json').read_text('utf8'))['especies']:
    if e['cat'] not in ('CR','EN','VU','NT','LC') or e['amb'] not in ('agua','ribera','mar') or not e['fuentes'] or not all(f[0].startswith('https://') for f in e['fuentes']) or any(len(e[k])!=2 or not all(e[k]) for k in ('n','donde','sabe')): err.append(f"especie {e['sci']}: ficha incompleta")
import hashlib
for f in ('textos.js','extras.js','mapa.js','modos.js','mapa2d.js','visitas.js'):
    if f'src="{f}?v={hashlib.sha256((R/f).read_bytes()).hexdigest()[:8]}"' not in (R/'index.html').read_text('utf8'): err.append(f'{f} cambió: corre herramientas/version.py')
# Portugués: cada texto conserva cifras, citas y enlaces del original, y no falta ninguno en los datos
PT=json.loads((R/'pt.json').read_text('utf8'));sg=lambda x:sorted(re.findall(r'\{[^}]*\}|<a [^>]*>',x));nu=lambda x:sorted(re.findall(r'\d+(?:[.,:]\d+)*',re.sub(r'<[^>]*>|\{[^}]*\}','',x)))
for a,b in PT.items():
    if not b or sg(a)!=sg(b) or nu(a)!=nu(b): err.append(f'pt.json: cifras, citas o enlaces distintos en «{a[:60]}»')
def pares(x):
    if isinstance(x,dict):
        for v in x.values(): yield from pares(v)
    elif isinstance(x,list):
        if len(x)==2 and all(isinstance(i,str) for i in x) and x[0]!=x[1] and re.search(r'[a-záéíóúñ]{3} [a-záéíóúñ]',x[0]) and not x[0].startswith('http') and not x[1].startswith('http'): yield x[0]
        else:
            for v in x: yield from pares(v)
falta=sorted({t for f in ('datos','vacios','areas','vida','ecos','canales','puntos','especies','compromisos','reportes','recuperacion','resultados','esencial','visita','agua_rural','zonas','fiabilidad','cambios') for t in pares(json.loads((R/f'{f}.json').read_text('utf8'))) if t not in PT})
for t in falta: avi.append(f'pt.json: falta traducir «{t[:80]}»')
for x in avi: print('AVISO',x)
for x in err: print('ERROR',x)
print('corte',d['corte'],'·',len(d['los_almendros'])+len(d['san_enrique']),'mediciones ·',len(d['eventos']),'eventos');sys.exit(bool(err))
