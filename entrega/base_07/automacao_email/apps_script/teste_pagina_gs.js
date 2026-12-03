// [2026.12.01] Testa a página de pedido do App da Web (Formulario.html + enviarPedidoPagina, registrarPedidoDireto_,
// avisarErroRegistro_ e doGet) com o Google simulado. Rodar: node teste_pagina_gs.js
const fs = require('fs');
const vm = require('vm');
const path = require('path');
const {execFileSync} = require('child_process');

function formatDate(d, tz, fmt) {
  const p = Object.fromEntries(new Intl.DateTimeFormat('en-GB', {timeZone: tz, year: 'numeric', month: '2-digit',
    day: '2-digit', hour: '2-digit', hour12: false}).formatToParts(d).map((x) => [x.type, x.value]));
  if (fmt === 'yyyy-MM-dd') return p.year + '-' + p.month + '-' + p.day;
  if (fmt === 'H') return String(Number(p.hour));
  if (fmt === 'yyyy') return p.year;
  return p.day + '/' + p.month + '/' + p.year;
}
const PROPS = {EMAIL_RESPONSAVEL: 'responsavel@exemplo.org'};
const emails = [];
let templateAberto = null;
const ctx = {Date, Math, JSON, Number, String, Object, Array, Error, isNaN, console,
  Logger: {log: () => {}}, Utilities: {formatDate},
  PropertiesService: {getScriptProperties: () => ({getProperty: (k) => PROPS[k] || null, setProperty: (k, v) => { PROPS[k] = v; }})},
  MailApp: {getRemainingDailyQuota: () => 100, sendEmail: (m) => emails.push(m)},
  HtmlService: {
    createTemplateFromFile: (n) => { templateAberto = {nome: n}; return {evaluate: () => ({setTitle: (t) => { templateAberto.titulo = t;
      return {addMetaTag: () => 'PAGINA'}; }})}; },
    createHtmlOutput: (h) => ({setTitle: () => 'HTML:' + h})}};
vm.createContext(ctx);
vm.runInContext(fs.readFileSync(path.join(__dirname, 'Codigo.gs'), 'utf8'), ctx);

let falhas = 0;
function confere(c, m) { console.log((c ? '  ok   ' : '  FALHA ') + m); if (!c) falhas++; }

// o registro de verdade usa a planilha: aqui ele só guarda o que chegaria nela
const registrados = [];
vm.runInContext('registrarPedidoDireto_ = function (d, origem) { __reg.push({d: d, origem: origem}); ' +
                'return {titulo: "Pedido recebido", texto: "ok", ok: true, id: "SAB-0001"}; }', Object.assign(ctx, {__reg: registrados}));
const base = {local: 'M', estados: [], municipios: [], pontos: '', vertices: '', dataIni: '2025-01-01', dataFim: '2025-12-31',
  previsao: false, resolucao: 'Diária', enso: 'Sem filtro (todos os meses)', formato: vm.runInContext('CONFIG.FORMATOS[0][0]', ctx),
  variaveis: ['Todas as variáveis'], nome: 'Fulana de Tal', email: 'fulana@exemplo.org', inst: 'UTFPR', fin: 'Ensino', aceite: true};
const enviar = (f) => { registrados.length = 0; return ctx.enviarPedidoPagina(Object.assign({}, base, f)); };

console.log('[página -> mesmo código do formulário]');
let r = enviar({municipios: [{uf: 'Paraná', nome: 'Pato Branco'}, {uf: 'Paraná', nome: 'Clevelândia'}]});
confere(r.ok && registrados.length === 1 && registrados[0].d.codigo ===
        'v=1;res=D;tipo=M;uf=Paraná;mun=Pato Branco,Clevelândia;ini=2025-01-01;fim=2025-12-31;var=todas',
        'municípios: ' + (registrados[0] || {d: {}}).d.codigo);
confere(registrados[0].origem === 'Página de pedido' && registrados[0].d.consent === 'Aceito na página de pedido' &&
        registrados[0].d.email === 'fulana@exemplo.org' && registrados[0].d.fin === 'Ensino', 'origem, consentimento e dados do solicitante');
r = enviar({municipios: [{uf: 'Rio Grande do Sul', nome: "Sant'Ana Do Livramento"}, {uf: 'Santa Catarina', nome: 'Balneário Rincão'}]});
confere(registrados[0].d.codigo.indexOf("uf=Rio Grande do Sul,Santa Catarina;mun=Sant'Ana Do Livramento,Balneário Rincão") !== -1,
        'municípios de dois estados, com apóstrofo e um só do GAUL 2025');
r = enviar({local: 'E', estados: ['Paraná', 'Santa Catarina'], resolucao: 'Mensal', formato: vm.runInContext('CONFIG.FORMATOS[1][0]', ctx)});
confere(registrados[0].d.codigo === 'v=1;res=M;tipo=E;uf=Paraná,Santa Catarina;sep=1;ini=2025-01-01;fim=2025-12-31;var=todas;fmt=xlsx',
        'estados, mensal, Excel: ' + registrados[0].d.codigo);
r = enviar({local: 'C', pontos: 'Fazenda A; -26.2285; -52.6712\nSítio B; -26,1500; -52,7000', variaveis: ['Precipitação (mm)', 'Temperatura máxima (°C)']});
confere(/tipo=C;pts=-26\.228500 -52\.671200 Fazenda A\|-26\.150000 -52\.700000 Sítio B;.*var=pr,tmax$/.test(registrados[0].d.codigo),
        'pontos e duas variáveis: ' + registrados[0].d.codigo);
r = enviar({local: 'P', vertices: '-26.2; -52.7\n-26.2; -52.6\n-26.3; -52.6\n-26.3; -52.7', enso: 'El Niño forte (+1,5 a +1,9 °C)'});
confere(/tipo=P;pol=-26\.200000 -52\.700000,.*;enso=El_Nino_Forte$/.test(registrados[0].d.codigo), 'área e filtro ENSO: ' + registrados[0].d.codigo);
r = enviar({previsao: true, dataFim: '', municipios: [{uf: 'Paraná', nome: 'Pato Branco'}]});
confere(/fim=\d{4}-\d{2}-\d{2};/.test(registrados[0].d.codigo) && /previsão/.test(registrados[0].d.resumo), 'com a previsão: fim = último dia da previsão');

console.log('[pedido inválido: mensagem na tela, sem aviso ao responsável]');
emails.length = 0;
r = enviar({municipios: []});
confere(!r.ok && registrados.length === 0 && /munic/i.test(r.texto) && emails.length === 0, 'sem município: ' + r.texto);
r = enviar({aceite: false});
confere(!r.ok && /LGPD/.test(r.texto) && registrados.length === 0, 'sem a concordância LGPD: não registra');
r = enviar({email: 'sem-arroba'});
confere(!r.ok && /e-mail/i.test(r.texto) && registrados.length === 0, 'e-mail inválido: não registra');
r = enviar({dataIni: '1950-01-01'});
confere(!r.ok && /1961/.test(r.texto) && emails.length === 0, 'data antes de 1961: ' + r.texto);

console.log('[erro inesperado: o responsável recebe um e-mail]');
vm.runInContext('__montarOriginal = montarCodigo_; montarCodigo_ = function () { return {codigo: "v=1;x", resumo: ""}; };' +
                'registrarPedidoDireto_ = function () { throw new Error("planilha fora do ar"); };', ctx);
emails.length = 0;
r = enviar({municipios: [{uf: 'Paraná', nome: 'Pato Branco'}]});
confere(!r.ok && /responsável foi avisado/.test(r.texto) && emails.length === 1 &&
        /Erro ao registrar pedido \(Página de pedido\)/.test(emails[0].subject) && /planilha fora do ar/.test(emails[0].body) &&
        emails[0].to === 'responsavel@exemplo.org', 'e-mail "[SAB] Erro ao registrar pedido (Página de pedido)" para o responsável');
r = enviar({municipios: [{uf: 'Paraná', nome: 'Pato Branco'}]});
confere(emails.length === 1, 'o mesmo aviso não se repete em menos de 6 horas');
vm.runInContext('montarCodigo_ = __montarOriginal;', ctx);

// registrarPedidoDireto_ de verdade (o do Codigo.gs): planilha que não abre -> aviso
const ctx2 = Object.assign({}, ctx);
vm.createContext(ctx2);
vm.runInContext(fs.readFileSync(path.join(__dirname, 'Codigo.gs'), 'utf8'), ctx2);
vm.runInContext('abasRegistro_ = function () { throw new Error("sem permissão na planilha"); };', ctx2);
for (const k of Object.keys(PROPS)) if (k.indexOf('AVISO_') === 0) delete PROPS[k];
emails.length = 0;
r = ctx2.registrarPedidoDireto_({codigo: 'v=1;res=D', email: 'a@b.co', resumo: '', nome: '', inst: '', fin: '', consent: ''}, 'Painel SAB');
confere(!r.ok && /planilha de pedidos/.test(r.texto) && emails.length === 1 && /\(Painel SAB\)/.test(emails[0].subject),
        'botão do painel: planilha que não abre avisa o responsável');

console.log('[doGet]');
vm.runInContext('registrarPedidoDireto_ = function (d, origem) { __reg.push({d: d, origem: origem}); ' +
                'return {titulo: "Pedido recebido", texto: "ok", ok: true}; }', ctx2);
ctx2.__reg = registrados;
registrados.length = 0;
confere(ctx2.doGet({parameter: {}}) === 'PAGINA' && templateAberto.nome === 'Formulario', 'sem código: abre a página de pedido (Formulario)');
confere(/LGPD/.test(ctx2.doGet({parameter: {codigo: 'v=1;res=D', email: 'a@b.co'}})) && registrados.length === 0,
        'com código e sem aceite: não registra');
ctx2.doGet({parameter: {codigo: 'v=1;res=D;tipo=E;uf=Paraná', email: 'a@b.co', aceite: '1', nome: 'A'}});
confere(registrados.length === 1 && registrados[0].origem === 'Painel SAB' && registrados[0].d.consent === 'Aceito no painel SAB',
        'botão do painel: registra como antes (origem Painel SAB)');
const cfg = ctx2.configPagina_();
confere(cfg.finalidades.length === 5 && cfg.limites.municipios === 30 && cfg.enso.length === 10 && Object.keys(cfg.uf).length === 27,
        'a página recebe as listas do CONFIG');

console.log('[Formulario.html]');
const modelo = fs.readFileSync(path.join(__dirname, 'Formulario_modelo.html'), 'utf8');
const pagina = fs.readFileSync(path.join(__dirname, 'Formulario.html'), 'utf8');
const m = pagina.match(/var MUNICIPIOS = (\{.*?\});\n/);
const mun = m ? JSON.parse(m[1]) : {};
const total = Object.values(mun).reduce((a, v) => a + v.length, 0);
confere(Object.keys(mun).length === 27 && total === 5570 && mun['Rio Grande do Sul'].indexOf('Pinto Bandeira') !== -1 &&
        mun['São Paulo'].indexOf('Embu Das Artes') !== -1 && !JSON.stringify(mun).match(/Waterbody|Unknown/i),
        `lista do GAUL 2025: ${total} municípios em ${Object.keys(mun).length} estados`);
const nomesLogo = modelo.match(/__LOGO_\w+?__/g) || [];
confere(nomesLogo.join(',') === '__LOGO_utfpr__,__LOGO_ppgag__,__LOGO_labspec__,__LOGO_nubrava__',
        'logos na ordem UTFPR, PPGAG, LabSpec, NUBRAVA');
let kLogo = 0;
// [visual 2026.12.04] imagens na ordem em que aparecem no modelo: as 4 logos e, se houver, os mapas da capa (0,1°)
const nomesImg = modelo.match(/__(?:LOGO|MAPA)_\w+?__/g) || [];
const semLogos = pagina.replace(/data:image\/png;base64,[A-Za-z0-9+/=]+/g, () => nomesImg[kLogo++]);
let kAlt = 0;
const nomesAlt = modelo.match(/__ALT_\w+?__/g) || [];
const semAlturas = semLogos.replace(/--h: \d+px/g, () => '--h: ' + nomesAlt[kAlt++]);
confere(kAlt === 4, 'cada logo com a sua altura (mesma área visual)');
confere(kLogo === nomesImg.length && nomesLogo.length === 4, `as 4 logos (e ${nomesImg.length - 4} imagem(ns) de mapa) embutidas como PNG`);
// [capa] as faixas de cor dos mapas do normal entram no lugar de __FAIXAS_NORMAL__ (pesquisa/dados/capa_mapa_faixas.json)
const semFaixas0 = semAlturas.replace(/var FN = \{"normal_precipitacao".*?\}\};/, 'var FN = __FAIXAS_NORMAL__;');
// [capa, 03/12] a normal anual por região entra no lugar de __NORMAL_REGIOES__ (pesquisa/dados/capa_normal_regioes.json)
const semFaixas = semFaixas0.replace(/var NORMAL_REG = \{"normal"[^\n]*?\};(?=\n)/, 'var NORMAL_REG = __NORMAL_REGIOES__;');
confere(semFaixas.replace(m[0], 'var MUNICIPIOS = __MUNICIPIOS__;\n') === modelo, 'Formulario.html = o modelo + a lista + as logos (nada mais)');
confere((pagina.match(/<\?!= config \?>/g) || []).length === 1, 'um único ponto de entrada do CONFIG (<?!= config ?>)');
const js = pagina.slice(pagina.indexOf('<script>') + 8, pagina.lastIndexOf('</script>')).replace('<?!= config ?>', JSON.stringify(cfg));
const tmp = path.join(require('os').tmpdir(), 'pagina_sab_' + process.pid + '.js');
fs.writeFileSync(tmp, js);
let sintaxe = true;
try { execFileSync(process.execPath, ['--check', tmp]); } catch (e) { sintaxe = false; }
fs.unlinkSync(tmp);
confere(sintaxe, 'o script da página compila');
confere(js.indexOf('.enviarPedidoPagina(f)') !== -1 && /google\.script\.run/.test(js), 'a página envia por google.script.run.enviarPedidoPagina');

console.log(falhas ? `\n${falhas} FALHA(S)` : '\nPÁGINA OK');
process.exit(falhas ? 1 : 0);
