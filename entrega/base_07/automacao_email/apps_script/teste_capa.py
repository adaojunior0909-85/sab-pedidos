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
    cfg = json.dumps({'nome': 'SAB', 'locais': [], 'regioes': {}, 'variaveis': [['Precipitação (mm)', 'pr']],
                      'formatos': [], 'enso': [], 'municipios': []})
    html = open(os.path.join(AQUI, 'Formulario.html'), encoding='utf-8').read().replace('<?!= config ?>', cfg)
    pag = os.path.join(tempfile.mkdtemp(), 'capa.html')
    open(pag, 'w', encoding='utf-8').write(html)
    js = r"""
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
(async()=>{const b=await chromium.launch();const out={};
for (const [nome,vp] of [['computador',{width:1440,height:900}],['celular',{width:390,height:900}]]){
 const p=await b.newPage({viewport:vp});const er=[];p.on('pageerror',e=>er.push(e.message));
 await p.route('**/capa_anomalia/**',async r=>{const n=r.request().url().split('/capa_anomalia/')[1].split('?')[0];
  await r.fulfill({status:200,headers:{'access-control-allow-origin':'*'},contentType:n.endsWith('json')?'application/json':'image/png',body:fs.readFileSync(path.join(process.argv[2],n))});});
 await p.goto('file://'+process.argv[1]);await p.waitForTimeout(1200);
 const L=[];
 for (const per of ['normal','ultimos30','proximos']) for (const mo of ['valor','dif']) for (const v of [0,1,2]) {
  if (per==='normal' && mo==='dif') continue;
  await p.click('.mapa-periodo[data-p="'+per+'"]'); if(per!=='normal') await p.click('#mapa-modo button[data-modo="'+mo+'"]');
  await p.click('.mapa-aba[data-m="'+v+'"]'); await p.waitForTimeout(60);
  L.push(await p.evaluate(([per,mo,v])=>({per,mo,v,src:document.getElementById('mapa-capa').getAttribute('src'),
   titulo:document.getElementById('mapa-titulo').textContent,
   cores:[...document.querySelectorAll('#leg-cores i')].map(i=>getComputedStyle(i).backgroundColor),
   marcas:[...document.querySelectorAll('#leg-marcas span')].map(s=>s.textContent),
   h1:Math.round(document.querySelector('.hero h1').getBoundingClientRect().top),
   agora:document.getElementById('mapa-agora').innerText}),[per,mo,v]));}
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
            rot = f'{x["per"]}/{x["mo"]}/{"pr tmax tmin".split()[x["v"]]}'
            src = x['src']
            dados = (base64.b64decode(src.split(',', 1)[1]) if src.startswith('data:')
                     else open(os.path.join(ANOM, src.split('/capa_anomalia/')[1].split('?')[0]), 'rb').read())
            leg = {rgb(c) for c in x['cores']}
            extra = cores_png(dados) - leg
            ok(len(x['cores']) == 9 and len(x['marcas']) == 8, f'{rot}: legenda com 9 cores e 8 limites')
            ok(not extra, f'{rot}: todas as cores do mapa estão na legenda' + (f' (fora: {sorted(extra)[:3]})' if extra else ''))
            t = x['titulo']
            ok('SAB' not in t and 'resolução' not in t, f'{rot}: título direto ("{t}")')
            un = '(%)' if (x['mo'] == 'dif' and x['v'] == 0 and x['per'] != 'normal') else ('(mm)' if x['v'] == 0 else '(°C)')
            ok(t.endswith(un), f'{rot}: unidade {un} no título')
            if x['per'] != 'normal':
                J = res['janelas'][x['per']]
                d = lambda s: s[8:10] + '/' + s[5:7]  # noqa: E731
                ok(d(J['inicio']) in t and d(J['fim']) in t, f'{rot}: datas da janela no título')
                for de in J['destaques']:
                    ok(de['texto'].split(': ', 1)[1] in x['agora'], f'{rot}: caixa Agora traz "{de["texto"][:40]}..."')
    print('\n' + ('CAPA OK' if not falhas else f'{len(falhas)} FALHA(S)'))
    sys.exit(1 if falhas else 0)


if __name__ == '__main__':
    main()
