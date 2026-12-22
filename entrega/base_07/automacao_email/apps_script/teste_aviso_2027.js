// [2026.12.22c] Textos de 2027 nas demais partes da página, escritos antes da mudança.
// [2026.12.22] Aviso da previsão, opção F-1 ("pode" do responsável de 22/12/2026 15:28:10 UTC): o banco vai só até
// 31/12/2026. Testa o Codigo.gs (montarCodigo_) e a página Formulario.html (já montada), antes e depois da virada de
// 01/01/2027 no horário de Brasília. Rodar: node teste_aviso_2027.js
// A parte da página usa o jsdom (npm install jsdom); sem ele, o teste falha.
const fs = require('fs');
const vm = require('vm');
const path = require('path');
const {JSDOM} = require('jsdom');

const RealDate = Date;
let falhas = 0;
function confere(c, m) { console.log((c ? '  ok   ' : '  FALHA ') + m); if (!c) falhas++; }

// ------------------------------------------------------------------ Codigo.gs
function formatDate(d, tz, fmt) {
  const p = Object.fromEntries(new Intl.DateTimeFormat('en-GB', {timeZone: tz, year: 'numeric', month: '2-digit',
    day: '2-digit', hour: '2-digit', hour12: false}).formatToParts(d).map((x) => [x.type, x.value]));
  if (fmt === 'yyyy-MM-dd') return p.year + '-' + p.month + '-' + p.day;
  if (fmt === 'H') return String(Number(p.hour));
  if (fmt === 'yyyy') return p.year;
  return p.day + '/' + p.month + '/' + p.year;
}
const ctx = {Date: RealDate, Math, JSON, Number, String, Object, Array, Error, isNaN, console,
  Logger: {log: () => {}}, Utilities: {formatDate}};
vm.createContext(ctx);
vm.runInContext(fs.readFileSync(path.join(__dirname, 'Codigo.gs'), 'utf8'), ctx);
const CONFIG = vm.runInContext('CONFIG', ctx);

const DEZ22 = new RealDate('2026-12-22T12:00:00-03:00');
const JAN05 = new RealDate('2027-01-05T12:00:00-03:00');
const MSG = 'O SAB vai só até 31/12/2026; não há dados para o período pedido.';
const base = {local: CONFIG.LOCAIS.M, resolucao: 'Diária', dataIni: '2025-01-01', dataFim: '2025-12-31', previsao: 'Não',
  enso: 'Sem filtro (todos os meses)', formato: CONFIG.FORMATOS[0][0], variaveis: 'Todas as variáveis', estadosSel: '',
  estados: '', estadoMun: '', munPorEstado: {}, municipios: 'Pato Branco - PR', munOutros: '', pontos: '', vertices: ''};
const montar = (v, agora) => {
  try { return ctx.montarCodigo_(Object.assign({}, base, v), agora); } catch (e) { return {erro: e.message}; }
};
const datas = (r) => ((r.codigo || '').match(/ini=(\d{4}-\d{2}-\d{2});fim=(\d{4}-\d{2}-\d{2})/) || []).slice(1).join(' ');

console.log('[Codigo.gs antes da virada, 22/12/2026]');
let r = montar({}, DEZ22);
confere(datas(r) === '2025-01-01 2025-12-31', 'pedido de 2025 não muda: ' + datas(r));
r = montar({dataIni: '2026-12-01', dataFim: '', previsao: 'Sim'}, DEZ22);
confere(datas(r) === '2026-12-01 2026-12-31' && /31\/12\/2026/.test(r.resumo), 'com previsão: fim em 31/12/2026, não em 06/01/2027 (' + datas(r) + ')');
r = montar({dataIni: '2026-12-01', dataFim: '2027-03-01'}, DEZ22);
confere(datas(r) === '2026-12-01 2026-12-31' && /31\/12\/2026/.test(r.resumo), 'data final em 2027 vira 31/12/2026 (' + datas(r) + ')');
r = montar({dataIni: '2027-01-01', dataFim: '2027-01-31'}, DEZ22);
confere(r.erro === MSG, 'data inicial em 2027: ' + (r.erro || datas(r)));
r = montar({dataIni: '2026-11-01', dataFim: '', previsao: 'Sim'}, new RealDate('2026-11-10T12:00:00-03:00'));
confere(datas(r) === '2026-11-01 2026-11-25', 'longe da virada a previsão segue hoje + 15: ' + datas(r));

console.log('[Codigo.gs depois da virada, 05/01/2027]');
r = montar({dataIni: '2027-01-02', dataFim: '2027-01-04'}, JAN05);
confere(r.erro === MSG, 'data inicial em 2027: ' + (r.erro || datas(r)));
r = montar({dataIni: '2026-06-01', dataFim: '2027-01-04'}, JAN05);
confere(datas(r) === '2026-06-01 2026-12-31', 'cruza o ano: ' + datas(r));
r = montar({dataIni: '2026-12-01', dataFim: '', previsao: 'Sim'}, JAN05);
confere(datas(r) === '2026-12-01 2026-12-31' && /dados até 31\/12\/2026, fim do banco SAB/.test(r.resumo), 'previsão marcada depois da virada: diz o fim dos dados (' + r.resumo + ')');
r = montar({dataIni: '2026-12-01', dataFim: '2026-12-31', enso: CONFIG.ENSO[2][0]}, JAN05);
confere(!!r.codigo && /a previsão entra sempre/.test(r.resumo), 'filtro ENSO mantém a frase (dezembro pode vir como previsão): ' + r.resumo);

console.log('[Codigo.gs: código vindo do painel]');
const cod = (ini, fim) => 'v=1;res=D;tipo=M;uf=Paraná;mun=Pato Branco;ini=' + ini + ';fim=' + fim + ';var=todas';
r = montar({codigo: cod('2026-12-01', '2027-01-05')}, DEZ22);
confere(r.codigo === cod('2026-12-01', '2026-12-31'), 'fim em 2027 vira 31/12/2026: ' + r.codigo);
r = montar({codigo: cod('2027-01-01', '2027-01-05')}, DEZ22);
confere(r.erro === MSG, 'início em 2027: ' + (r.erro || r.codigo));
r = montar({codigo: cod('2025-01-01', '2025-12-31'), resumo: 'x'}, DEZ22);
confere(r.codigo === cod('2025-01-01', '2025-12-31') && r.resumo === 'x', 'código dentro do banco passa igual');

// ------------------------------------------------------------------ página
const html = fs.readFileSync(path.join(__dirname, 'Formulario.html'), 'utf8')
  .replace('<?!= config ?>', JSON.stringify(vm.runInContext('configPagina_()', ctx)));
const resumo = fs.readFileSync(path.join(__dirname, '..', '..', '..', '..', 'pesquisa', 'dados', 'capa_anomalia', 'resumo.json'), 'utf8');

async function pagina(instante) {
  const t = new RealDate(instante).getTime();
  const erros = [];
  const dom = new JSDOM(html, {runScripts: 'dangerously', pretendToBeVisual: true, url: 'https://exemplo.invalid/',
    beforeParse(w) {
      const D = w.Date;
      w.Date = class extends D { constructor(...a) { if (a.length) super(...a); else super(t); } static now() { return t; } };
      w.matchMedia = () => ({matches: false, addEventListener() {}, addListener() {}});
      w.HTMLElement.prototype.scrollIntoView = () => {};
      w.fetch = () => Promise.resolve({ok: true, json: () => Promise.resolve(JSON.parse(resumo))});
      w.google = {script: {run: {}}};
      w.addEventListener('error', (e) => erros.push(e.message));
    }});
  await new Promise((ok) => setTimeout(ok, 300));
  return {d: dom.window.document, erros, w: dom.window};
}
const visivel = (el) => { for (; el; el = el.parentElement) if (el.hidden) return false; return true; };

(async () => {
  const d22 = await pagina('2026-12-22T12:00:00-03:00');
  const d31 = await pagina('2026-12-31T23:30:00-03:00');     // já é 2027 em UTC; em Brasília ainda não
  const j01 = await pagina('2027-01-01T00:30:00-03:00');
  const ler = (p) => {
    const d = p.d, txt = (sel) => Array.from(d.querySelectorAll(sel)).filter(visivel).map((e) => e.textContent).join(' | ');
    return {antes: txt('[data-banco="antes"]'), depois: txt('[data-banco="depois"]'),
      mais15: visivel(d.getElementById('n-prev')), aba: visivel(d.querySelector('.mapa-periodo[data-p="proximos"]')),
      abaUlt: visivel(d.querySelector('.mapa-periodo[data-p="ultimos30"]')),
      caixa: visivel(d.getElementById('previsao')), marcada: d.getElementById('previsao').checked,
      fimOff: d.getElementById('data-fim').disabled};
  };
  const A1 = 'o banco SAB atual vai só até 31/12/2026. Por isso a previsão do tempo vai, no máximo, até essa data.';
  const A2 = 'O SAB está sem previsão do tempo e sem dados de 2027 por enquanto, e ainda sem data para voltar.';
  for (const [nome, p] of [['22/12/2026', d22], ['31/12/2026 23h30 de Brasília', d31]]) {
    console.log('[página em ' + nome + ']');
    const x = ler(p);
    confere(p.erros.length === 0, 'sem erro no script: ' + p.erros.join('; '));
    confere(x.antes.indexOf(A1) !== -1 && x.depois === '', 'aviso 1 visível, aviso 2 escondido');
    confere(x.mais15 && x.aba && x.abaUlt && x.caixa, '"+15 dias", aba e caixa da previsão visíveis');
  }
  console.log('[página em 01/01/2027 00h30 de Brasília]');
  const y = ler(j01);
  confere(j01.erros.length === 0, 'sem erro no script: ' + j01.erros.join('; '));
  confere(y.depois.indexOf(A2) !== -1 && y.antes === '', 'aviso 2 visível, aviso 1 escondido');
  confere(!y.mais15 && !y.aba && !y.caixa && !y.marcada && !y.fimOff, '"+15 dias", aba e caixa escondidos; data final liberada');
  confere(y.abaUlt, 'aba "Últimos 30 dias" segue visível');
  confere(!/marcar a previsão/.test((() => { j01.d.getElementById('data-ini').value = '2026-01-01';
    j01.d.getElementById('data-fim').value = ''; j01.d.getElementById('pedido').dispatchEvent(new j01.w.Event('submit', {cancelable: true}));
    return j01.d.getElementById('falta').textContent; })()), 'depois da virada não manda marcar a caixa escondida: ' + j01.d.getElementById('falta').textContent);
  // [2026.12.22b] "pode" de 22/12/2026 15:55:38 UTC: aviso centralizado; subtítulo e etapa 2 trocam em 01/01/2027
  console.log('[aviso centralizado na largura da faixa de números]');
  const regra = (html.match(/\.hero \.aviso-banco\s*\{([^}]*)\}/) || [])[1] || '';
  confere(/(^|;|\s)width:\s*100%;/.test(regra) && /max-width:\s*760px;/.test(regra) && /justify-self:\s*center;/.test(regra),
    'regra do aviso: width 100%, max-width 760px e justify-self center: ' + regra.trim());
  confere((html.match(/\.aviso-banco\s*\{/g) || []).length === 1, 'uma regra só para o aviso (nada o desalinha depois)');
  confere(fs.readFileSync(path.join(__dirname, 'Formulario_modelo_previa.html'), 'utf8') ===
    fs.readFileSync(path.join(__dirname, 'Formulario_modelo.html'), 'utf8'), 'a _previa é igual ao modelo');
  console.log('[subtítulo e frase da etapa 2]');
  const mostrado = (el) => Array.from(el.childNodes).map((n) => n.nodeType === 3 ? n.textContent : (n.hidden ? '' : mostrado(n))).join('');
  const frases = (p) => [mostrado(p.d.querySelector('p.sub')).trim(), mostrado(p.d.querySelector('#t-periodo ~ p')).trim()];
  const SUB1 = 'Dados agrometeorológicos diários em grade de 0,1° (cerca de 11 km) para todo o Brasil, de 1961 até a previsão dos próximos 15 dias.';
  const SUB2 = 'Dados agrometeorológicos diários em grade de 0,1° (cerca de 11 km) para todo o Brasil, de 1961 a 2026.';
  for (const [nome, p, sub, etapa] of [['22/12', d22, SUB1, 'De 1961 até a previsão dos próximos dias.'],
    ['31/12 23h30', d31, SUB1, 'De 1961 até a previsão dos próximos dias.'], ['01/01 00h30', j01, SUB2, 'De 1961 a 2026.']]) {
    const [s, e] = frases(p);
    confere(s === sub, nome + ': subtítulo: ' + s);
    confere(e === etapa, nome + ': etapa 2: ' + e);
  }
  // [2026.12.22c] "pode" de 22/12/2026 23:03 UTC (com a confirmação "pode"): frases que citavam previsão, a partir de 01/01/2027
  console.log('[textos de 2027 nas demais partes da página]');
  const visto = (el) => Array.from(el.childNodes).map((n) => n.nodeType === 3 ? n.textContent
    : (n.nodeType !== 1 || n.hidden || /^(SCRIPT|STYLE|TEMPLATE)$/.test(n.tagName) ? '' : visto(n))).join('');
  const TROCAS = [
    ['1', 'os próximos dias são previsão (GFS) e erram mais quanto mais distantes', 'ainda pode receber correções; os últimos dias de dezembro de 2026 podem aparecer como previsão (GFS) até chegar a reanálise.'],
    ['2', 'os dias de previsão entram sempre', 'em que ele ocorreu; dias que ainda estiverem como previsão, no fim de 2026, entram sempre.'],
    ['3', 'Previsão (até 15 dias): GFS (NOAA/NCEP).', 'Fim de 2026, até chegar a reanálise: GFS (NOAA/NCEP).'],
    ['4', 'calibrado pelo SAB. Próximos dias: previsão do GFS (NOAA/NCEP).', 'calibrado pelo SAB; os últimos dias de dezembro podem ser previsão do GFS (NOAA/NCEP) até chegar a reanálise.'],
    ['5', 'de 1961 até a previsão) está no Google Earth Engine', '(0,1°, de 1961 a 2026) está no Google Earth Engine'],
    ['6', 'Previsão de 1 a 15 dias', null],
    ['7', 'ainda são previsão', null]];
  for (const p of [d22, d31, j01]) {
    p.d.querySelector('.mapa-periodo[data-p="ultimos30"]').click();
  }
  await new Promise((ok) => setTimeout(ok, 100));
  for (const [nome, p, depois] of [['22/12', d22, false], ['31/12 23h30', d31, false], ['01/01 00h30', j01, true]]) {
    const t = visto(p.d.body).replace(/\s+/g, ' ');
    confere(t.indexOf('Total dos últimos 30 dias') !== -1, nome + ': tabela dos últimos 30 dias desenhada');
    for (const [n, velho, novo] of TROCAS) {
      confere((t.indexOf(velho) !== -1) === !depois, nome + ': (' + n + ') texto antigo ' + (depois ? 'some' : 'aparece'));
      if (novo) confere((t.indexOf(novo) !== -1) === depois, nome + ': (' + n + ') texto novo ' + (depois ? 'aparece' : 'escondido'));
    }
    confere(p.d.querySelector('.numeros').classList.contains('tres') === depois, nome + ': (8) faixa em ' + (depois ? '3' : '4') + ' colunas');
    confere(p.erros.length === 0, nome + ': sem erro no script: ' + p.erros.join('; '));
  }
  confere(/\.numeros\.tres\s*\{\s*grid-template-columns:\s*repeat\(3,\s*minmax\(0,\s*1fr\)\);\s*\}/.test(html),
    '(8) regra de 3 colunas (mais forte que a de 2 colunas do celular)');
  console.log('[textos das versões]');
  const txt = d22.d.body.textContent;
  confere(!/versão em uso \(V1\.7\)/.test(txt) && !/ainda não gravada/.test(txt) && !/ainda não tem a correção por região/.test(txt),
    'a página não diz mais que a V1.7 está em uso nem que a V1.8 não foi gravada');
  confere(/A V1\.8[^.]*gravada em 04\/12\/2026/.test(txt), 'diz que a V1.8 foi gravada em 04/12/2026');
  d22.w.close(); d31.w.close(); j01.w.close();
  console.log(falhas ? '\nFALHAS: ' + falhas : '\nAVISO DE 2027 OK');
  process.exit(falhas ? 1 : 0);
})();
