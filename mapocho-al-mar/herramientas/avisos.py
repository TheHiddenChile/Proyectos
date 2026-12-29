"""Genera los avisos (Atom) desde cambios.json: avisos.xml para todo y avisos/<comuna>.xml para cada una. Uso: python3 herramientas/avisos.py"""
import json,re,unicodedata
from pathlib import Path
from xml.sax.saxutils import escape
R=Path(__file__).resolve().parents[1];R=R if (R/'region.json').exists() else Path('out')
W='https://thehiddenchile.github.io/Proyectos/mapocho-al-mar/'
slug=lambda n:re.sub(r'[^a-z0-9]+','-',unicodedata.normalize('NFD',n).encode('ascii','ignore').decode().lower())
C=json.loads((R/'cambios.json').read_text('utf8'))['cambios'];N=[o['n'] for o in json.loads((R/'region.json').read_text('utf8'))['comunas']]
def feed(tit,url,yo,L):
    L=sorted(L,key=lambda c:c['fecha'],reverse=True)[:40];f=(L[0]['fecha'] if L else '2026-12-27')+'T15:00:00-03:00'
    e=''.join(f"<entry><title>{escape(c['titulo'][0])}</title><id>{W}#cambio-{c['id']}</id><updated>{c['fecha']}T15:00:00-03:00</updated><link href=\"{url}\"/><summary>{escape(c['texto'][0])}</summary></entry>\n" for c in L)
    return f'<?xml version="1.0" encoding="utf-8"?>\n<feed xmlns="http://www.w3.org/2005/Atom" xml:lang="es"><title>{escape(tit)}</title><id>{yo}</id><updated>{f}</updated><link href="{url}"/><link rel="self" href="{yo}"/><author><name>José Miguel Aránguiz Cádiz</name></author>\n{e}</feed>\n'
(R/'avisos').mkdir(exist_ok=True)
(R/'avisos.xml').write_text(feed('Mapocho al Mar: todos los cambios',W,W+'avisos.xml',C),'utf8')
for n in N:
    s=slug(n);(R/'avisos'/f'{s}.xml').write_text(feed(f'Mapocho al Mar: {n}',f'{W}#comuna={s}',f'{W}avisos/{s}.xml',[c for c in C if c['comunas']=='*' or n in c['comunas']]),'utf8')
print(len(N)+1,'avisos')
