# Playbook: the “AI in the Right Place” map, from an empty folder

**🇧🇷 [Português](PLAYBOOK.md) · 🇺🇸 [English](PLAYBOOK.en.md) · 🇪🇸 [Español](PLAYBOOK.es.md)**

## 1. Directory tree

```
a-verdade-ia-first/
├── kit/
│   ├── mapa.py               the fixed-rule engine
│   ├── processo-exemplo.csv  a fictional store process
│   └── pedido.md             the prompt for the AI
└── tests/test_mapa.py
```

## 2. Design

```
processo.csv ──> read (validate) ──> classify (3 questions) ──> mapa.md
```

## 3. Build

```bash
mkdir -p meu-mapa/kit meu-mapa/tests && cd meu-mapa && git init
```

Ask Claude Code or Codex:

```
Create kit/mapa.py using only the Python standard library. It reads a CSV with passo,entrada(fixa|livre),regra(sim|nao),erro_caro(sim|nao)
and generates a Markdown table: regra+fixa = MOTOR; regra+livre = AI READS + MOTOR DECIDES; no rule = AI.
If a mistake would be costly, the AI stops at AL4 for you to validate the result, and the engine asks for a review. Do not call any AI service or make network requests.
Validate the CSV and include the line number in each error message. Create tests/test_mapa.py with unittest tests for each rule and each error.
```

The reference implementation is in [kit/mapa.py](kit/mapa.py).

## 4. Test

```bash
python3 -m unittest discover -s tests -v
python3 kit/mapa.py kit/processo-exemplo.csv
```

All tests should pass, and the example should report “3 out of 7 steps don’t need AI.”

## 5. Use it for your own process

Copy the example CSV, replace the steps, and run `python3 kit/mapa.py processo.csv -o mapa.md`.

## 6. Scheduling

Run the map whenever the process changes. Set schedules, limits, and alerts for the automations you build from it.