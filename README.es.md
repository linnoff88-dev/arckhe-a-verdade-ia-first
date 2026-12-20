# La verdad sobre IA First

[![La verdad sobre IA First](capa/capa.png)](https://linnoff88-dev.github.io/arckhe-a-verdade-ia-first/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

Un kit breve para quienes creen que «IA First» significa ponerlo todo en manos de la IA. No es así: consiste en pensar primero en cómo la inteligencia artificial cambia el proceso y luego asignar cada paso a quien corresponda, ya sea un programa convencional, la IA o tú. Incluye el método «IA en el lugar adecuado», la escalera de AL1 a AL5 y un mapa que indica quién hace cada paso. Está pensado para quienes llevan un trabajo o un negocio. El mapa requiere Python 3.

## 📖 Guía de uso

Guía completa: **https://linnoff88-dev.github.io/arckhe-a-verdade-ia-first/guia/es/**

## Qué incluye el kit

| Archivo | Para qué sirve |
|---|---|
| [kit/A-VERDADE.md](kit/A-VERDADE.md) | Qué es IA First, qué no es y las tres preguntas |
| [kit/ESCADA.md](kit/ESCADA.md) | La importancia de la escalera de AL1 a AL5 |
| [kit/DOMINIO.md](kit/DOMINIO.md) | Por qué dominar la terminal (el concepto, no la pantalla negra) |
| [kit/pedido.md](kit/pedido.md) | Instrucciones listas para pegar en la IA |
| [kit/mapa.py](kit/mapa.py) | Lee tu proceso e indica quién hace cada paso |
| [PLAYBOOK.md](PLAYBOOK.md) | Construir el mapa a partir de una carpeta vacía |

## El proceso, de principio a fin

1. 🧠 **Elige un proceso** de tu trabajo que se repita cada semana.
2. 🧠 **Enumera los pasos** en un CSV como [kit/processo-exemplo.csv](kit/processo-exemplo.csv): `passo,entrada,regra,erro_caro`.
3. ⚙️ **Genera el mapa:** `python3 kit/mapa.py processo.csv -o mapa.md`
4. 🧠 **Lee el mapa** y elige un paso marcado como MOTOR para automatizarlo primero.
5. 🤖 **Construye con la IA en la terminal:** pega las [instrucciones](kit/pedido.md) en Claude Code o en Codex, en la carpeta de tu proceso.
6. 🧠 **Comprueba tu dominio:** ¿sabes crear, ejecutar y administrar lo que obtuviste? ([kit/DOMINIO.md](kit/DOMINIO.md))
7. 🧠 **Sube un peldaño** solo cuando el actual funcione tan bien que ya te aburra ([kit/ESCADA.md](kit/ESCADA.md)).

🧠 tú · ⚙️ script · 🤖 IA en la terminal.

## Instalación técnica

Necesitas Python 3 (solo la biblioteca estándar) y git. En Windows, el comando suele ser `python` en lugar de `python3`.

```bash
git clone https://github.com/linnoff88-dev/arckhe-a-verdade-ia-first
cd a-verdade-ia-first
python3 kit/mapa.py kit/processo-exemplo.csv
python3 -m unittest discover -s tests -v
```

El mapa no usa la red, claves ni IA. Es un punto de partida: tú conoces el coste real de cada paso y el riesgo para tu negocio.