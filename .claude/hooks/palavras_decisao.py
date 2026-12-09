#!/usr/bin/env python3
# Gancho do SAB: assunto de decisão vai para o subagente decisor-sab (Opus, esforço alto).
import json, sys, unicodedata
try:
    p = json.load(sys.stdin).get("prompt") or ""
except Exception:
    sys.exit(0)
t = "".join(c for c in unicodedata.normalize("NFD", p.lower()) if unicodedata.category(c) != "Mn")
if "capa" in t and "decid" not in t: sys.exit(0)
chaves = ("decidir", "decida", "decidimos", "resultado final", "quadro unico", "quadro de evidencias",
          "nova emenda", "propor emenda", "aplicar a regra", "nao inferioridade", "auditoria", "auditar")
if any(k in t for k in chaves):
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "UserPromptSubmit", "additionalContext":
        "ASSUNTO DE DECISÃO (gancho do SAB): delegue a análise ao subagente decisor-sab (Opus, esforço alto) "
        "e apresente o quadro e a recomendação dele. A decisão é do responsável; regra 0 continua valendo."}},
        ensure_ascii=False))
