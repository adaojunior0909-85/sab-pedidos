# Auditoria da capa da página de pedido (mapas, legendas, textos e caixa "Agora"), nas 18 combinações
# (normal / últimos 30 dias / próximos dias × valor / diferença × 3 variáveis), no computador e no celular.
#   python teste_capa.py [pasta com resumo.json e os PNG da anomalia]   (padrão: pesquisa/dados/capa_anomalia)
# Precisa do Formulario.html já montado (montar_pagina_pedido.py) e do Playwright.
import base64
import io
import json
import os
import re
import subprocess
import sys
import tempfile

import numpy as np
from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.join(AQUI, '..', '..', '..', '..')
ANOM = sys.argv[1] if len(sys.argv) > 1 else os.path.join(RAIZ, 'pesquisa', 'dados', 'capa_anomalia')
falhas = []


def ok(cond, msg):
    print(('  ok   ' if cond else '  FALHA ') + msg)
    if not cond:
        falhas.append(msg)


def cores_png(dados):
    a = np.array(Image.open(io.BytesIO(dados)).convert('RGBA'))
    a = a[a[..., 3] > 0][:, :3]
    return {'#%02x%02x%02x' % tuple(c) for c in np.unique(a, axis=0)}


def main():
    res = json.load(open(os.path.join(ANOM, 'resumo.json'), encoding='utf-8'))
    if 'faixas' not in res:
        print('  FALHA resumo.json sem "faixas" (gerado antes da emenda 4): a página mostra só o normal')
        sys.exit(1)
    # a configuração real da página (configPagina_ do Codigo.gs), como o Apps Script entrega
    cfg = subprocess.run(['node', '-e', """
const vm=require('vm'),fs=require('fs');const ctx={Date,Math,JSON,Number,String,Object,Array,Error,isNaN,console,
 Logger:{log:()=>{}},Utilities:{formatDate:(d)=>d.toISOString().slice(0,10)},
 PropertiesService:{getScriptProperties:()=>({getProperty:()=>null,setProperty:()=>{}})}};
vm.createContext(ctx);vm.runInContext(fs.readFileSync('Codigo.gs','utf8'),ctx);
console.log(JSON.stringify(vm.runInContext('configPagina_()',ctx)));"""], capture_output=True, text=True, cwd=AQUI,
                         check=True).stdout.strip()
    html = open(os.path.join(AQUI, 'Formulario.html'), encoding='utf-8').read().replace('<?!= config ?>', cfg)
    pag = os.path.join(tempfile.mkdtemp(), 'capa.html')
    open(pag, 'w', encoding='utf-8').write(html)
    js = r"""
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
(async()=>{const b=await chromium.launch();const out={};
for (const [nome,vp] of [['computador',{width:1440,height:900}],['celular',{width:390,height:900}]]){
 const p=await b.newPage({viewport:vp});const er=[];p.on('pageerror',e=>er.push(e.message));
 await p.route('**/capa_anomalia/**',async r=>{const n=r.request().url().split('/capa_anomalia/')[1].split('?')[0];
  await r.fulfill({status:200,headers:{'access-control-allow-origin':'*'},contentType:n.endsWith('json')?'application/json':'image/png',body:fs.readFileSync(path.join(process.argv[3],n))});});
 await p.goto('file://'+process.argv[2]);await p.waitForTimeout(1200);
 const L=[];
 for (const per of ['normal','ultimos30','proximos']) for (const v of [0,1,2]) {
  await p.click('.mapa-periodo[data-p="'+per+'"]'); await p.click('.mapa-aba[data-m="'+v+'"]'); await p.waitForTimeout(80);
  L.push(await p.evaluate(([per,v])=>{const pn=(x,img)=>({src:document.getElementById(img).getAttribute('src'),
    rot:(document.getElementById('rot-'+x)||{}).textContent||'',
    cores:[...document.querySelectorAll('#leg-cores-'+x+' i')].map(i=>getComputedStyle(i).backgroundColor),
    marcas:[...document.querySelectorAll('#leg-marcas-'+x+' span')].map(s=>s.textContent)});
   const duplo=!document.getElementById('painel-b').hidden;
   return {per,v,duplo,titulo:document.getElementById('mapa-titulo').textContent,
    paineis: duplo?[pn('a','mapa-capa'),pn('b','mapa-dif')]:[pn('a','mapa-capa')],
    h1:Math.round(document.querySelector('.hero h1').getBoundingClientRect().top+window.scrollY),
    larg:[...document.querySelectorAll('.painel img')].filter(i=>i.offsetParent).map(i=>Math.round(i.getBoundingClientRect().width)),
    agora:document.getElementById('mapa-agora').innerText};},[per,v]));}
 out[nome]={L,er};await p.close();}
console.log(JSON.stringify(out));await b.close();})();
"""
    arq_js = os.path.join(tempfile.mkdtemp(), 'capa.js')
    open(arq_js, 'w').write(js)
    r = subprocess.run(['node', arq_js, pag, os.path.abspath(ANOM)], capture_output=True, text=True, cwd=AQUI)
    if r.returncode:
        print(r.stderr[-2000:])
        sys.exit(1)
    out = json.loads(r.stdout)
    res = json.load(open(os.path.join(ANOM, 'resumo.json'), encoding='utf-8'))
    rgb = lambda s: '#%02x%02x%02x' % tuple(int(x) for x in re.findall(r'\d+', s)[:3])  # noqa: E731
    for disp, o in out.items():
        print(f'== {disp}')
        ok(not o['er'], f'sem erro de script ({o["er"][:1]})')
        ok(len({x['h1'] for x in o['L']}) == 1, f'título parado nas {len(o["L"])} combinações ({sorted({x["h1"] for x in o["L"]})})')
        for x in o['L']:
            rot = f'{x["per"]}/{"pr tmax tmin".split()[x["v"]]}'
            ok(x['duplo'] == (x['per'] != 'normal'), f'{rot}: {"dois mapas" if x["per"] != "normal" else "um mapa"} (larguras {x["larg"]} px)')
            t = x['titulo']
            ok('SAB' not in t and 'resolução' not in t, f'{rot}: título direto ("{t}")')
            if x['per'] == 'normal':
                ok(t.endswith('(mm/ano)' if x['v'] == 0 else '(°C)'), f'{rot}: unidade no título')
                ok(x['paineis'][0]['rot'].endswith('(mm/ano)' if x['v'] == 0 else '(°C)'),
                   f'{rot}: legenda com a unidade ("{x["paineis"][0]["rot"]}")')
                # tabela da aba Normal = normal anual por região (resumo, se trouxer; senão a da página)
                na = res.get('normal_anual') or json.load(open(os.path.join(RAIZ, 'pesquisa', 'dados', 'capa_normal_regioes.json'),
                                                               encoding='utf-8'))['regioes']
                ok('climatologia 1961–2025 · média anual' in x['agora'].lower().split('\n')[0] and '30 dias' not in x['agora'].lower().split('\n')[0],
                   f'{rot}: tabela segue a aba Normal (título: {x["agora"].splitlines()[0] if x["agora"] else ""})')
                # 2026.12.03d: as três variáveis na mesma linha (precipitação mm/ano, temperaturas °C), unidades no cabeçalho
                ok('(mm/ano)' in x['agora'] and '(°C)' in x['agora'], f'{rot}: unidades no cabeçalho da tabela')
                for n, g in na.items():
                    alvo = [f"{round(g['precipitacao_mm_ano']):,}".replace(',', '.'),
                            f"{g['tmax_C']:.1f}".replace('.', ','), f"{g['tmin_C']:.1f}".replace('.', ',')]
                    ok(re.search(re.escape(n) + r'\s+' + r'\s+'.join(re.escape(z) for z in alvo) + r'(\s|$)', x['agora']) is not None,
                       f'{rot}: {n} = {" | ".join(alvo)}')
            else:
                J = res['janelas'][x['per']]
                d = lambda s: s[8:10] + '/' + s[5:7]  # noqa: E731
                ok(d(J['inicio']) in t and d(J['fim']) in t, f'{rot}: datas da janela no título')
                un_v, un_d = ('(mm)', '(%)') if x['v'] == 0 else ('(°C)', '(°C)')
                ok(x['paineis'][0]['rot'].endswith(un_v) and x['paineis'][1]['rot'].endswith(un_d),
                   f'{rot}: unidades dos dois painéis ({x["paineis"][0]["rot"]} | {x["paineis"][1]["rot"]})')
                pr = x['v'] == 0
                vn = ('precipitacao', 'tmax', 'tmin')[x['v']]
                campo, cv, cn = (('precipitacao_pct', 'precipitacao_mm', 'precipitacao_normal_mm') if pr
                                 else (f'{vn}_C', f'{vn}_media_C', f'{vn}_normal_C'))

                from decimal import Decimal, ROUND_HALF_UP   # o meio vai para longe do zero, como na página

                def arred(z):
                    return Decimal(str(z)).quantize(Decimal('1') if pr else Decimal('0.1'), ROUND_HALF_UP)

                def val(z):
                    r_ = arred(z)
                    return ('−' if r_ < 0 else '') + str(abs(r_)).replace('.', ',') + (' mm' if pr else ' °C')

                def dif(z):
                    r_ = arred(z)
                    return ('+' if r_ > 0 else '−' if r_ < 0 else '') + str(abs(r_)).replace('.', ',') + ('%' if pr else ' °C')
                E_ = J.get('el_nino')
                for n, g in J['regioes'].items():
                    partes = [val(g[cv]), dif(g[campo])]
                    if E_:
                        partes += [val(E_['regioes'][n][cv]), dif(E_['regioes'][n][campo])]
                    partes.append(val(g[cn]))
                    padrao = re.escape(n) + r'\s*(fora do padrão)?\s*' + r'(?:\s*\S*\s*mais \w+)?\s*'.join(re.escape(p) for p in partes)  # 03/12: palavra após a diferença
                    ok(re.search(padrao, x['agora']) is not None, f'{rot}: {n} = {" | ".join(partes)} (valor, diferença, El Niño forte, normal)')
                if J.get('el_nino'):
                    ok(all(str(a) in x['agora'] for a in J['el_nino']['anos']), f'{rot}: anos de El Niño forte na caixa')
                if res.get('enso'):
                    ok((res['enso'].get('cpc') or res['enso'])['classe'] in x['agora'], f'{rot}: contexto do ENSO na caixa')
                    ok(('oficial do cpc' if res['enso'].get('cpc') else 'estimativa do sab') in x['agora'].lower(),
                       f'{rot}: diz se o RONI é oficial ou estimativa')
                ok(('previst' if x['per'] == 'proximos' else 'dos últimos 30 dias') in x['agora'].lower() and 'Climatologia 1961–2025' in x['agora'],
                   f'{rot}: cabeçalhos da tabela')
            for k, pn in enumerate(x['paineis']):
                src = pn['src']
                dados = (base64.b64decode(src.split(',', 1)[1]) if src.startswith('data:')
                         else open(os.path.join(ANOM, src.split('/capa_anomalia/')[1].split('?')[0]), 'rb').read())
                leg = {rgb(c) for c in pn['cores']}
                extra = cores_png(dados) - leg
                nome = 'valor' if k == 0 else 'diferença'
                ok(len(pn['cores']) == 9 and len(pn['marcas']) == 8, f'{rot} {nome}: legenda com 9 cores e 8 limites {pn["marcas"]}')
                ok(not extra, f'{rot} {nome}: todas as cores do mapa estão na legenda' + (f' (fora: {len(extra)} cores)' if extra else ''))
    print('\n' + ('CAPA OK' if not falhas else f'{len(falhas)} FALHA(S)'))
    sys.exit(1 if falhas else 0)


if __name__ == '__main__':
    main()
