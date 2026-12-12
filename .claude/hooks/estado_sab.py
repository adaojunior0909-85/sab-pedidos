#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Estado do SAB gerado por PROGRAMA (não pelo modelo), no início de toda conversa (gancho SessionStart).
Lê direto do validacoes-2, sem checkout: situação de cada tarefa (entrada mais nova entre todos os fila_estado*.json,
como a situacao_dep do fila.py), último LOG de quem falhou ou roda, últimos commits e decisões mais novas.
Também pode ser rodado à mão: python3 .claude/hooks/estado_sab.py"""
import json
import subprocess
import sys
from datetime import datetime, timedelta

RAMO = "origin/validacoes-2"
BASE = "rotinas/conferencia/"


def git(*a, timeout=60):
    r = subprocess.run(["git", *a], capture_output=True, text=True, timeout=timeout)
    return r.stdout if r.returncode == 0 else ""


def quando(e, agora=None):
    """Momento da última mudança de uma entrada de estado ('dd/mm HH:MM' de fim ou início, sem ano: vale o ano
    de agora ou o anterior, o que não passar de 1 dia à frente). Liberada à mão ({'situacao': 'pendente', 'tentativas': 0},
    sem horário) conta como a mais nova."""
    agora = (agora or datetime.now()).replace(tzinfo=None)
    for t in [e[k] for k in ('fim', 'inicio') if e.get(k)]:
        for ano in (agora.year, agora.year - 1):
            try:
                q = datetime.strptime(f"{ano}/{t}", '%Y/%d/%m %H:%M')
            except (ValueError, TypeError):
                continue
            if q <= agora + timedelta(days=1):          # [11/12/2026] marca sem ano: a mais recente até 1 dia à frente
                return q
    return datetime.max if e.get('situacao') == 'pendente' else datetime.min


def saida(texto):
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": texto}},
                     ensure_ascii=False))


def main():
    linhas = []
    try:
        git("fetch", "-q", "--depth=60", "origin", "validacoes-2", timeout=90)
    except subprocess.TimeoutExpired:
        pass
    topo = git("log", "-1", "--format=%h %ci", RAMO).strip()
    if not topo:
        saida("ESTADO DO SAB: não consegui ler o validacoes-2 (git fetch falhou). Avise o responsável e não "
              "afirme estado de tarefa sem conferir o fila_estado e o LOG.")
        return
    arquivos = [a for a in git("ls-tree", "--name-only", RAMO, BASE).split()
                if a.split("/")[-1].startswith("fila_estado") and a.endswith(".json")]
    melhor = {}
    for arq in arquivos:
        try:
            dados = json.loads(git("show", f"{RAMO}:{arq}") or "{}")
        except ValueError:
            continue
        for tid, e in dados.items():
            if isinstance(e, dict) and (tid not in melhor or quando(e) > quando(melhor[tid])):
                melhor[tid] = e
    grupos = {"rodando": [], "falhou": [], "pendente": [], "esperando a vez (sem situação)": []}
    for tid, e in sorted(melhor.items()):
        s = e.get("situacao")
        chave = s if s in grupos else ("esperando a vez (sem situação)" if not s else None)
        if chave:
            grupos[chave].append((tid, e))
    linhas.append(f"ESTADO DO SAB GERADO POR PROGRAMA ({datetime.now():%d/%m %H:%M} UTC; validacoes-2 em {topo}).")
    linhas.append("São FATOS lidos dos arquivos: não os contradiga. Para tarefa fora desta lista, confira o "
                  "fila_estado e o LOG antes de afirmar qualquer estado.")
    for nome, itens in grupos.items():
        if not itens:
            linhas.append(f"- {nome}: nenhuma")
            continue
        linhas.append(f"- {nome}:")
        for tid, e in itens:
            info = ", ".join(f"{k}={e[k]}" for k in ("inicio", "fim", "tentativas") if k in e)
            extra = ""
            if nome in ("falhou", "rodando"):
                ult = [l.strip() for l in git("show", f"{RAMO}:{BASE}logs/{tid}.txt").splitlines() if l.strip()]
                if ult:
                    extra = f" | LOG: {ult[-1][:160]}"
            linhas.append(f"    {tid} ({info}){extra}")
    oks = sorted(((quando(e), tid) for tid, e in melhor.items() if e.get("situacao") == "ok"), reverse=True)[:8]
    if oks:
        linhas.append("- ok mais recentes: " + "; ".join(f"{tid} ({q:%d/%m %H:%M})" for q, tid in oks))
    linhas.append("ÚLTIMOS COMMITS DO validacoes-2:")
    for l in git("log", "-15", "--format=%h %cd %s", "--date=format:%d/%m %H:%M", RAMO).splitlines():
        linhas.append("    " + l[:150])
    dec = git("show", f"{RAMO}:registro/SAB_V2_DECISOES.md").splitlines()
    if dec:
        linhas.append("DECISÕES NO TOPO DO registro/SAB_V2_DECISOES.md (as mais novas):")
        for l in dec[:12]:
            if l.startswith("**"):
                linhas.append("    " + l[:220])
        linhas.append("SEÇÕES DE ESTADO E DECISÃO EM VIGOR (cabeçalhos e primeiras linhas):")
        dentro, n = False, 0
        for l in dec:
            if l.startswith("## "):
                dentro = any(m in l for m in ("✅", "🔄", "⏸", "EM VIGOR"))
                n = 0
                if dentro:
                    linhas.append("  " + l[:200])
                continue
            if dentro and l.strip() and n < 4:
                linhas.append("    " + l[:220])
                n += 1
    saida("\n".join(linhas)[:9500])


if __name__ == "__main__":
    try:
        main()
    except Exception as erro:
        saida(f"ESTADO DO SAB: o programa de estado falhou ({erro}). Confira o fila_estado e o LOG antes de "
              "afirmar estado de tarefa.")
    sys.exit(0)
