# The Truth About AI First

[![The Truth About AI First](capa/capa.png)](https://linnoff88-dev.github.io/arckhe-a-verdade-ia-first/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

A short kit for anyone who thinks “AI First” means handing everything over to AI. Instead, start by thinking about how AI changes the process, then assign each step to whoever or whatever is best suited to it: conventional software, AI, or you. The kit includes the AI in the Right Place method, the AL1–AL5 ladder, and a map that shows who does each step. It’s for anyone who manages a workflow or runs a business. The map requires Python 3.

## 📖 User guide

Full guide: **https://linnoff88-dev.github.io/arckhe-a-verdade-ia-first/guia/en/**

## What’s in the kit

| File | What it’s for |
|---|---|
| [kit/A-VERDADE.md](kit/A-VERDADE.md) | What AI First means, common misconceptions, and the three questions |
| [kit/ESCADA.md](kit/ESCADA.md) | Why the AL1–AL5 ladder matters |
| [kit/DOMINIO.md](kit/DOMINIO.md) | Why mastering the terminal matters and what that skill means beyond the black screen |
| [kit/pedido.md](kit/pedido.md) | A ready-to-paste AI prompt |
| [kit/mapa.py](kit/mapa.py) | Reads your process and tells you who does each step |
| [PLAYBOOK.md](PLAYBOOK.md) | Build the map from an empty folder |

## The process from start to finish

1. 🧠 **Choose a process** from your work that repeats every week.
2. 🧠 **List the steps** in a CSV like [kit/processo-exemplo.csv](kit/processo-exemplo.csv) using `passo,entrada,regra,erro_caro`.
3. ⚙️ **Generate the map** with `python3 kit/mapa.py processo.csv -o mapa.md`
4. 🧠 **Read the map** and choose one step marked `MOTOR` to automate first.
5. 🤖 **Build with AI in the terminal** by pasting the [prompt](kit/pedido.md) into Claude Code or Codex from your process folder.
6. 🧠 **Check your mastery.** Can you create, run, and manage what you built? ([kit/DOMINIO.md](kit/DOMINIO.md))
7. 🧠 **Move up one rung** only when the current one has become reliably boring ([kit/ESCADA.md](kit/ESCADA.md)).

🧠 you · ⚙️ script · 🤖 AI in the terminal.

## Installation

You’ll need Python 3 (the standard library is enough) and git. On Windows, the command is usually `python` instead of `python3`.

```bash
git clone https://github.com/linnoff88-dev/arckhe-a-verdade-ia-first
cd a-verdade-ia-first
python3 kit/mapa.py kit/processo-exemplo.csv
python3 -m unittest discover -s tests -v
```

The map runs locally without an API key or AI. It gives you a starting point. You know the true cost of each step and the risks your business faces.