"""Crea pulso.json: sensores de la DGA en Los Almendros y su historia desde 1980.

Uso: python3 herramientas/pulso.py RUTA_mapocho-maipo-data [dga_mapocho_alto.csv]
- RUTA: copia de https://github.com/Saryace/mapocho-maipo-data (descarga diaria de la DGA).
- CSV: extracto de la base histórica de la DGA (https://mapas2.mop.gob.cl/) publicado en
  https://github.com/mvillalobosc/mapocho_sim (data/). Si se omite, se conserva la historia ya guardada.
Solo usa la biblioteca estándar. Nunca interpola: una hora sin dato queda en null.
"""
import csv, json, re, sys
from datetime import datetime, timedelta
from pathlib import Path
R = Path(__file__).resolve().parents[1]
EST = '05722002-3'
NP = {'8281': 'mn', '8145': 'cu', '5020': 'ce', '6020': 'ph'}
ERR = {'2022-11-02'}  # la base trae pH 686 y conductividad 2234 ese día: error evidente de digitación

def num(x):
    try: return float(x)
    except (TypeError, ValueError): return None

def cuantil(v, q):
    v = sorted(v); i = (len(v)-1)*q; a = int(i); b = min(a+1, len(v)-1)
    return round(v[a]+(v[b]-v[a])*(i-a), 3)

def sensores(ruta):
    H = {}; ult = None
    for a in sorted((ruta/'datos/calidad/dga_en_linea').glob('*.csv')):
        for f in csv.DictReader(a.open(encoding='utf8')):
            if f['codigo_bna'] != EST: continue
            ce, ph, tu = num(f['conductividad_us_cm']), num(f['ph']), num(f['turbiedad_ntu'])
            if ph is not None and not 0 <= ph <= 14: ph = None
            if ce is None and ph is None and tu is None: continue
            x = H.setdefault(f['fecha_hora'][:13], [[], [], []])
            for l, v in zip(x, (ce, ph, tu)):
                if v is not None: l.append(v)
            ult = max(ult or '', f['fecha_hora']), ; ult = ult[0]
            if ult == f['fecha_hora']: U = {'hora': ult, 'ce': ce, 'ph': ph, 'tu': tu}
    k = sorted(H); d0, d1 = (datetime.strptime(x, '%Y-%m-%dT%H') for x in (k[0], k[-1]))
    o = {'inicio': k[0]+':00', 'ultima': U, 'ce': [], 'ph': [], 'tu': []}
    while d0 <= d1:
        x = H.get(d0.strftime('%Y-%m-%dT%H'), [[], [], []])
        o['ce'].append(round(max(x[0])) if x[0] else None)
        o['ph'].append(round(min(x[1]), 2) if x[1] else None)
        o['tu'].append(round(max(x[2])) if x[2] else None)
        d0 += timedelta(hours=1)
    return o

def historia(ruta):
    S = {k: [] for k in NP.values()}
    for f in csv.reader(ruta.open(encoding='utf8')):
        if f[1].strip() != EST or f[6].strip() not in NP: continue
        d = datetime.strptime(f[10].strip(), '%d-%m-%Y').strftime('%Y-%m-%d'); v = num(f[12])
        if v is None or d in ERR: continue
        S[NP[f[6].strip()]].append([d, v, 1 if f[13].strip() == '<' else 0])
    o = {}
    for k, l in S.items():
        l.sort(); v = [x[1] for x in l]
        o[k] = {'n': len(l), 'desde': l[0][0], 'hasta': l[-1][0], 'p5': cuantil(v, .05), 'med': cuantil(v, .5), 'p95': cuantil(v, .95), 'max': max(v), 'min': min(v)}
        if k in ('mn', 'cu'):
            o[k]['muestras'] = l; o[k]['sobre_norma'] = sum(x > .2 for x in v)
            o[k]['fecha_max'] = max(l, key=lambda x: x[1])[0]
    return o

def laboratorio(ruta):
    """Muestras de la DGA desde 2026 en el mismo punto, que la base histórica aún no trae."""
    o = {'mn': [], 'cu': []}
    for f in csv.DictReader((ruta/'datos/calidad/dga_laboratorio.csv').open(encoding='utf8')):
        if f['clave'] in ('Mn', 'Cu') and re.search('ALMENDROS', f['lugar'], re.I) and f['fecha'] >= '2026' and num(f['valor']) is not None:
            o[f['clave'].lower()].append([f['fecha'], num(f['valor']), 1 if f['calificador'] == '<' else 0, f['informe']])
    for l in o.values(): l.sort()
    return o

if __name__ == '__main__':
    ruta = Path(sys.argv[1]); p = R/'pulso.json'
    ant = json.loads(p.read_text('utf8')) if p.exists() else {}
    s = sensores(ruta); h = historia(Path(sys.argv[2])) if len(sys.argv) > 2 else ant['historia']
    o = {'estacion': 'Río Mapocho en Los Almendros, DGA '+EST, 'corte': s['ultima']['hora'][:10], 'provisorio': True,
         'fuente': 'https://snia.mop.gob.cl/dgasat/pages/dgasat_main/dgasat_main.htm', 'fuente_historia': 'https://mapas2.mop.gob.cl/',
         'sensores': s, 'historia': h, 'laboratorio': laboratorio(ruta)}
    t = json.dumps(o, ensure_ascii=False, indent=1)
    t = re.sub(r'\[\s+([^\[\]{}]*?)\s+\]', lambda m: '['+re.sub(r'\s*\n\s*', ' ', m.group(1))+']', t)
    p.write_text(t+'\n', 'utf8'); json.loads(t)
    print('corte', o['corte'], '·', len(s['ce']), 'horas ·', {k: v['n'] for k, v in h.items()}, '·', {k: len(v) for k, v in o['laboratorio'].items()})
