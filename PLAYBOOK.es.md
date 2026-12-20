# Playbook: el mapa «IA en el lugar correcto», desde una carpeta vacía

**🇧🇷 [Português](PLAYBOOK.md) · 🇺🇸 [English](PLAYBOOK.en.md) · 🇪🇸 [Español](PLAYBOOK.es.md)**

## 1. Árbol

```
a-verdade-ia-first/
├── kit/
│   ├── mapa.py               el motor de reglas fijas
│   ├── processo-exemplo.csv  un proceso ficticio de una tienda
│   └── pedido.md             la solicitud para la IA
└── tests/test_mapa.py
```

## 2. Diseño

```
processo.csv ──> leer (valida) ──> clasificar (3 preguntas) ──> mapa.md
```

## 3. Construir

```bash
mkdir -p meu-mapa/kit meu-mapa/tests && cd meu-mapa && git init
```

Pídele a Claude Code o a Codex que haga lo siguiente:

```
Crea kit/mapa.py usando solo la biblioteca estándar de Python. Lee un CSV con passo,entrada(fixa|livre),regra(sim|nao),erro_caro(sim|nao)
y genera una tabla en Markdown: regra+fixa = MOTOR; regra+livre = IA LEE + MOTOR DECIDE; sin regla = IA.
Si equivocarse sale caro, la IA se detiene en AL4 (tú validas) y el motor pide una revisión. No llames a la IA ni accedas a la red.
Valida el CSV e indica el número de línea en cada mensaje de error. Crea tests/test_mapa.py con unittest para cada regla y cada error.
```

El código de referencia está en [kit/mapa.py](kit/mapa.py).

## 4. Probar

```bash
python3 -m unittest discover -s tests -v
python3 kit/mapa.py kit/processo-exemplo.csv
```

Todas las pruebas deben pasar y el ejemplo debe mostrar «3 de 7 pasos no necesitan IA».

## 5. Usarlo en tu proceso

Copia el CSV de ejemplo, cambia los pasos y ejecuta `python3 kit/mapa.py processo.csv -o mapa.md`.

## 6. Programación

No hay ninguna. El mapa se ejecuta cuando cambia el proceso. A las automatizaciones que crees a partir de él les asignas un horario, un límite y una alarma.