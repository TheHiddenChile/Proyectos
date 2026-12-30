"""Marca en index.html la versión de cada programa, para que nadie mezcle una página nueva con código guardado. Correr tras editar mapa.js, textos.js, modos.js o extras.js."""
import hashlib,re
from pathlib import Path
R=Path(__file__).resolve().parents[1];p=R/'index.html';s=p.read_text('utf8')
for f in ('textos.js','mapa2d.js','visitas.js','modos.js','extras.js','mapa.js'):
    h=hashlib.sha256((R/f).read_bytes()).hexdigest()[:8];s,n=re.subn(rf'src="{re.escape(f)}(\?v=\w+)?"',f'src="{f}?v={h}"',s);assert n==1,f
p.write_text(s,'utf8');print('versión lista')
