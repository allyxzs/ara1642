# ARA 1642 — Scientific Method Planner

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="120" alt="ARA 1642 logo">

**A clear question is half the experiment.**

## What it does

A local, private, zero-dependency agent for hypothesis, variables and experiment design planner. It runs only on your machine, explains its numbers, and never sends data anywhere. Hypothesis, variables, controls and replicates — designed before the first trial.

![print](assets/print.png)

## Chart

![grafico](assets/grafico.svg)

## Deterministic demo

Example input (`exemplo/exemplo.json`):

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

Demo output (real, captured from the CLI):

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

## Run it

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

## Tests

```sh
make check
```

Tests cover the core logic, the three interface languages (same dictionary keys in EN/PT/ES, selector, saved preference) and that the three READMEs exist and link to each other. `make check` also diffs `assets/grafico.svg` against a fresh chart from the code.

## Privacy

Binds only to `127.0.0.1:16420`. No external network, no CDN, no telemetry, no accounts. Your input stays in memory for the request.

## Honest limits

Planning aid only: it does not replace a supervisor, ethics review or institutional protocol. Scores are transparent heuristics documented in the code, not certified measurements. Demo data is fictional and fixed (reference date 2026-12-18).

## License

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
