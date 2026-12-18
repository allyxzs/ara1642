# ARA 1642 — Planejador do Método Científico

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="120" alt="ARA 1642 logo">

**Uma pergunta clara é metade do experimento.**

## O que faz

Um agente local, privado e sem dependências para hypothesis, variables and experiment design planner. Roda só na sua máquina, explica seus números e nunca envia dados para lugar nenhum. Hipótese, variáveis, controles e réplicas — desenhados antes do primeiro ensaio.

![print](assets/print.png)

## Gráfico

![grafico](assets/grafico.svg)

## Demonstração determinística

Entrada de exemplo (`exemplo/exemplo.json`):

```json
{
  "question": "Does light intensity change seedling growth?",
  "hypothesis": "Seedlings under stronger light grow taller in 14 days.",
  "independent": "light intensity (lux)",
  "dependent": "height after 14 days (cm)",
  "controlled": [
    "water volume",
    "soil type",
    "temperature",
    "seed batch"
  ],
  "levels": [
    200,
    600,
    1200
  ],
  "replicates": 8,
  "controlGroup": true,
  "randomized": true,
  "measurement": "ruler, same hour daily"
}
```

Saída da demonstração (real, capturada do CLI):

```text
ARA 1642 Scientific Method Planner — score 100/100 (strong)
  completeness: 100
  controlledCount: 4
  totalTrials: 24
  issues: 0
  OK   research question stated
  OK   testable hypothesis written
  OK   independent variable named
  OK   dependent variable named
  OK   4 controlled variables
  OK   3 levels of the independent variable
  OK   8 replicates per level
  OK   control group present
  OK   assignment randomized
  OK   measurement method defined
  Plan: 3 levels x 8 replicates = 24 trials plus control group.
```

## Como rodar

```sh
./bin/ara1642 demo
./bin/ara1642 plan exemplo/exemplo.json
./bin/ara1642 grafico assets/grafico.svg
./bin/ara1642 serve   # http://127.0.0.1:16420
```

The web interface is complete in English, Portuguese and Spanish (EN/PT/ES selector, saved preference, English by default). Python standard library only.

## API

- `GET /api/health` → `{"ok":true,"agente":"ara1642","porta":16420}`
- `GET /api/demo` → demo input + result
- `POST /api/plan` → JSON input, JSON result (score, verdict, metrics)

## Testes

```sh
make check
```

Tests cover the core logic, the three interface languages (same dictionary keys in EN/PT/ES, selector, saved preference) and that the three READMEs exist and link to each other. `make check` also diffs `assets/grafico.svg` against a fresh chart from the code.

## Privacidade

Binds only to `127.0.0.1:16420`. No external network, no CDN, no telemetry, no accounts. Your input stays in memory for the request.

## Limites honestos

Auxílio de planejamento apenas: não substitui orientador, comitê de ética nem protocolo institucional. Scores are transparent heuristics documented in the code, not certified measurements. Demo data is fictional and fixed (reference date 2026-12-18).

## Licença

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
