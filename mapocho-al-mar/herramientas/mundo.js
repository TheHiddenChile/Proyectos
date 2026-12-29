const fs=require('fs'),t=require('./topojson-client-3.1.0/package/dist/topojson-client.js');
const r=(f,p)=>{const g=f.geometry,ps=g.type==='Polygon'?[g.coordinates]:g.coordinates;return ps.map(q=>q[0].map(c=>[+c[0].toFixed(p),+c[1].toFixed(p)]))};
const a=JSON.parse(fs.readFileSync('atl/world-atlas-2.0.2/package/countries-110m.json')),b=JSON.parse(fs.readFileSync('atl/world-atlas-2.0.2/package/countries-50m.json'));
const W=t.feature(a,a.objects.countries).features.filter(f=>f.properties.name!=='Chile').map(f=>r(f,1)).flat();
const C=r(t.feature(b,b.objects.countries).features.find(f=>f.properties.name==='Chile'),2).filter(q=>q.length>8);
fs.writeFileSync('out/mundo.json','{"mundo":[\n'+W.map(x=>JSON.stringify(x)).join(',\n')+'\n],"chile":[\n'+C.map(x=>JSON.stringify(x)).join(',\n')+'\n]}');console.log(W.length,C.length,C.map(q=>q.length).slice(0,9));
