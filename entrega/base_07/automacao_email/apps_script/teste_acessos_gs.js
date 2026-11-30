// [2026.12.02] Testa o contador de acessos da página (contarAcesso_ do Codigo.gs) com uma planilha simulada:
// duas aberturas no mesmo dia somam 2; um dia novo abre outra linha; planilha ocupada ou erro não impede a página.
const fs = require('fs');
const vm = require('vm');
const path = require('path');
let falhas = 0;
const confere = (ok, txt) => { console.log((ok ? '  ok   ' : '  FALHA ') + txt); if (!ok) falhas++; };

function aba(nome) {
  const linhas = [];
  return {nome, linhas,
    getLastRow: () => linhas.length,
    getRange: (l, c, nl, nc) => ({
      setValues: (v) => { v.forEach((x, i) => { linhas[l - 1 + i] = x.slice(); }); return {setFontWeight: () => {}}; },
      getDisplayValues: () => [linhas[l - 1].map((x) => String(x).replace(/^'/, ''))],
      setValue: (v) => { linhas[l - 1][c - 1] = v; }}),
    setFrozenRows: () => {},
    appendRow: (r) => linhas.push(r.slice())};
}
const abas = {};
let agora = new Date('2026-12-01T10:00:00-03:00');
let travaLivre = true;
const ctx = {
  console: {log: () => {}},
  SpreadsheetApp: {getActive: () => ({getSheetByName: (n) => abas[n] || null, insertSheet: (n) => (abas[n] = aba(n))})},
  LockService: {getScriptLock: () => ({tryLock: () => travaLivre, releaseLock: () => {}})},
  Utilities: {formatDate: (d) => new Date(d.getTime() - 3 * 3600e3).toISOString().slice(0, 10)},
  Date: class extends Date { constructor(...a) { super(...(a.length ? a : [agora.getTime()])); } }};
vm.createContext(ctx);
vm.runInContext(fs.readFileSync(path.join(__dirname, 'Codigo.gs'), 'utf8') + '\nthis.contarAcesso_ = contarAcesso_; this.CONFIG = CONFIG;', ctx);

ctx.contarAcesso_();
ctx.contarAcesso_();
const a = abas[ctx.CONFIG.ABA_ACESSOS];
confere(!!a && a.linhas[0].join('|') === 'Data|Aberturas da página', 'cria a aba "Acessos" com o cabeçalho');
confere(a.linhas.length === 2 && a.linhas[1][1] === 2, 'duas aberturas no mesmo dia: uma linha com 2');
confere(String(a.linhas[1][0]) === "'2026-12-01", 'a data fica como texto AAAA-MM-DD');
agora = new Date('2026-12-02T09:00:00-03:00');
ctx.contarAcesso_();
confere(a.linhas.length === 3 && a.linhas[2][1] === 1, 'dia novo: linha nova com 1');
travaLivre = false;
ctx.contarAcesso_();
confere(a.linhas[2][1] === 1, 'planilha ocupada: a abertura não é contada (e nada quebra)');
travaLivre = true;
ctx.SpreadsheetApp.getActive = () => { throw new Error('sem planilha'); };
let quebrou = false;
try { ctx.contarAcesso_(); } catch (e) { quebrou = true; }
confere(!quebrou, 'erro na planilha não impede a página de abrir');
const cod = fs.readFileSync(path.join(__dirname, 'Codigo.gs'), 'utf8');
confere(/function paginaPedido_\(\) \{\n  contarAcesso_\(\);/.test(cod), 'a página de pedido chama o contador');
confere(!/getEmail|getActiveUser|IP/.test(cod.slice(cod.indexOf('function contarAcesso_'), cod.indexOf('function configPagina_'))),
        'o contador não lê nenhum dado da pessoa');
console.log(falhas ? `\n${falhas} FALHA(S)` : '\nCONTADOR DE ACESSOS OK');
process.exit(falhas ? 1 : 0);
