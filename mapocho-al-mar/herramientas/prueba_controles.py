"""Controles que deben apagar todo lo que dependa de ellos. Voz simulada: cada frase dura 3 s y cancelar avisa con error, como en Chrome."""
import asyncio
from playwright.async_api import async_playwright
A=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--no-sandbox','--enable-unsafe-swiftshader']
STUB="""(()=>{window.dichos=[];let u0=null,to=0;const s={get speaking(){return !!u0},pending:false,getVoices:()=>[{lang:'es-CL',name:'x'}],cancel(){const u=u0;u0=null;clearTimeout(to);if(u)setTimeout(()=>u.onerror?.({error:'canceled'}),5)},resume(){},speak(u){dichos.push(u.text);u0=u;setTimeout(()=>u0===u&&u.onstart?.(),30);to=setTimeout(()=>{if(u0===u){u0=null;u.onend?.()}},3000)}};Object.defineProperty(window,'speechSynthesis',{value:s});window.SpeechSynthesisUtterance=function(t){this.text=t}})()"""
F=[];n=0
def ok(q,t):
    global n;n+=1
    if not q:F.append(t);print('FALLA',t)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=A)
        for nom,vp,h in(('pc',(1280,850),''),('cel',(390,844),'#plano')):
            c=await b.new_context(locale='es-CL',bypass_csp=True,viewport={'width':vp[0],'height':vp[1]});q=await c.new_page();E=[]
            q.on('pageerror',lambda e:E.append(str(e)+(e.stack or '')[:300]));await q.add_init_script(STUB)
            async def ro(r): await (r.continue_() if 'localhost' in r.request.url or r.request.url.startswith(('blob','data')) else r.abort())
            await c.route('**/*',ro);await q.goto('http://localhost:8123/index.html'+h);await q.wait_for_function("window.MAM&&document.querySelector('#mods details')",timeout=60000);await q.wait_for_timeout(1500);await q.mouse.click(5,5) if 0 else None
            J=q.evaluate;W=q.wait_for_timeout
            C=lambda s:J(f"document.querySelector({s!r}).click()")
            st=lambda:J("({t:document.querySelector('#hist h2')?.textContent,b:[...document.querySelectorAll('#hist .pg b')].map(e=>e.style.width).join(),p:document.querySelector('#hist [data-h=p]')?.textContent,v:document.querySelector('#hist [data-h=v]')?.textContent,h:speechSynthesis.speaking,n:dichos.length,z:document.querySelector('#hist').hidden})")
            # capas apagadas antes de la historia
            await J("MAM.ir('mar',true)");await C('#cap-plu');await C('#modo [data-v=blo]');await J("MAM.paso(40)")
            await C('#hbtn');await W(900);a=await st();ok(a['h'] and a['p']=='Pausar',nom+' parte con voz');ok(await J("MAM.S.caps.plu===1&&MAM.S.modo==='rel'"),nom+' la historia muestra el mar')
            await C('#hist [data-h=v]');await W(300);a=await st();await W(9000);z=await st();ok(not z['h'] and a['b']==z['b'] and a['t']==z['t'] and z['p']=='Reanudar' and z['v']=='Con voz',f'{nom} quitar la voz detiene el video {a} {z}')
            await C('#hist [data-h=p]');await W(700);z2=await st();ok(z2['b']!=z['b'] and not z2['h'] and z2['p']=='Pausar',nom+' reanudar sigue sin voz')
            await C('#hist [data-h=v]');await W(400);a=await st();ok(a['h'] and a['v']=='Sin voz',nom+' vuelve la voz')
            await C('#hist [data-h=p]');await W(300);a=await st();await W(1500);z=await st();ok(not z['h'] and a['b']==z['b'] and z['v']=='Sin voz',nom+' pausar calla la voz')
            await C('#hist [data-h=s]');await W(500);a=await st();ok(not a['h'] and a['t']!=z['t'] and a['p']=='Reanudar',nom+' avanzar en pausa no habla')
            await C('#hist [data-h=p]');await W(400);a=await st();ok(a['h'],nom+' reanudar vuelve a leer')
            await J("Object.defineProperty(document,'hidden',{value:true,configurable:true});document.dispatchEvent(new Event('visibilitychange'))");await W(200);a=await st();ok(not a['h'] and a['p']=='Reanudar',nom+' otra pestaña pausa');await J("Object.defineProperty(document,'hidden',{value:false,configurable:true})")
            for _ in range(8): await J("document.querySelector('#hist [data-h=s]')?.click()")
            await W(300);ok(await J("!!document.querySelector('#hist [data-h=r]')"),nom+' llega al final');await C('#hist [data-h=r]');await W(700);a=await st();ok(a['p']=='Pausar' and a['h'],nom+' ver de nuevo corre')
            await C('#hist .ce');await W(500);a=await st();ok(a['z'] and not a['h'],nom+' salir calla');ok(await J("MAM.S.caps.plu===0&&MAM.S.modo==='blo'&&MAM.S.q===40&&!document.querySelector('#cap-plu').checked"),nom+' al salir vuelve lo que había')
            await C('#hbtn');await W(300);await J("location.hash='#comuna=talagante'");await W(700);ok(await J("document.querySelector('#hist').hidden&&document.querySelector('#ficha').open&&!speechSynthesis.speaking"),nom+' enlace a comuna cierra la historia')
            # ficha
            await C('#ficha [data-a=voz]');await W(200);await J("location.hash='#comuna=vitacura'");await W(400);ok(await J("!speechSynthesis.speaking&&document.querySelector('#ficha [data-a=voz]').textContent==='Escuchar'"),nom+' otra comuna calla la anterior')
            await C('#ficha [data-a=lin]');await W(300);await C('#ficha [data-a=lin]');await W(2600);ok(await J("document.querySelector('#ficha [data-a=lin]').textContent==='Copiar enlace'"),nom+' copiar dos veces')
            await C('#ficha [data-a=voz]');await W(200);await q.keyboard.press('Escape');await W(300);ok(await J("!document.querySelector('#ficha').open&&!speechSynthesis.speaking&&MAM.S.foco===1"),nom+' Escape cierra solo la ficha')
            await q.keyboard.press('Escape');await W(200);ok(await J("MAM.S.foco===0"),nom+' segundo Escape suelta la comuna')
            # línea de tiempo
            await C('#play');await W(900);await J("document.querySelector('.az [data-n=Talagante]').click()");a=await J("MAM.S.q");await W(1200);ok(a==await J("MAM.S.q"),nom+' abrir comuna detiene la línea de tiempo');await C('#ficha .x')
            # rutas de aves
            await J("document.querySelector('[data-z=ruta]').click()");await W(2500);await q.screenshot(path=f'r_{nom}1.png');await C('#loc');await W(300);await J("MAM.ir('mundo',true)");await W(900);await q.screenshot(path=f'r_{nom}2.png')
            # marcar
            await J("MAM.ir('mar',true)");await C('#rp');await W(200);ok(await J("document.querySelector('#rp').textContent==='Cancelar'&&document.querySelector('#map').classList.contains('marcando')"),nom+' marcar');await C('#rp');ok(await J("!document.querySelector('#map').classList.contains('marcando')&&document.querySelector('#rp').textContent.startsWith('Marcar')&&!/Toca el lugar/.test(document.querySelector('#cap').textContent)"),nom+' cancelar marca')
            await C('#rp');await q.keyboard.press('Escape');ok(await J("!document.querySelector('#map').classList.contains('marcando')"),nom+' Escape cancela marca')
            # punto y restablecer
            await J("document.querySelector('[data-pt=\"8\"]').click()");await W(400);await C('#reset');await W(600);ok(await J("![...document.querySelectorAll('#labs .m')].some(e=>/El Monte/.test(e.textContent))"),nom+' restablecer quita el punto')
            # el panel conserva lo elegido al cambiar de lectura
            await J("document.querySelector('#rs').value='Talagante';0");await C('#lec [data-x=v]');ok(await J("document.querySelector('#rs').value==='Talagante'"),nom+' cambiar de lectura no borra lo elegido')
            await J("document.querySelector('#lang [data-l=\"1\"]').click()");await W(300);ok(await J("/Who do I call/.test(document.querySelector('#mods').innerText)"),nom+' idioma rehace el panel')
            # cada tabla se descarga, con sus filas y sin marcas internas
            await J("window.__b=[];const u0=URL.createObjectURL;URL.createObjectURL=b=>{__b.push(b);return u0.call(URL,b)};HTMLAnchorElement.prototype.click=function(){};0")
            for k in await J("[...document.querySelectorAll('[data-csv]')].map(b=>b.dataset.csv)"):
                await J(f"__b.length=0;document.querySelector('[data-csv={k}]').click()");x=await J("__b[0]?.text()") or '';ok(x.count('\n')>2 and not any(y in x for y in('{c:','undefined','<a ','[object')),f'{nom} descarga {k}')
            # ocultar una clase en la leyenda la quita también de la lista
            for l,k in(('a','A'),('t','S')):
                a=await J(f"MAM.lectura('{l}');document.querySelectorAll('#card button').length");d=await J(f"document.querySelector('#leg [data-k={k}]').click(),document.querySelectorAll('#card button').length");ok(d<a,f'{nom} ocultar {l} {k}')
            # de profesional a general no quedan colores ni alturas sin control
            await J("document.querySelector('#mdp').click();MAM.lectura('c');MAM.S.col='w';document.querySelector('#modo [data-v=blo]').click();document.querySelector('#mdg').click()");ok(await J("MAM.S.col==='c'&&MAM.S.modo==='rel'"),nom+' general limpia la vista')
            print(nom,'errores',E);ok(not E,nom+' sin errores')
            if nom=='pc':
                await q.pdf(path='k_print.pdf',prefer_css_page_size=True)
        print(n,'pruebas,',len(F),'fallas');await b.close()
asyncio.run(main())
