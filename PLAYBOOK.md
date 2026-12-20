# Playbook: o mapa "IA no lugar certo", da pasta vazia

**🇧🇷 [Português](PLAYBOOK.md) · 🇺🇸 [English](PLAYBOOK.en.md) · 🇪🇸 [Español](PLAYBOOK.es.md)**

## 1. Árvore

```
a-verdade-ia-first/
├── kit/
│   ├── mapa.py               o motor de regra fixa
│   ├── processo-exemplo.csv  um processo de loja, inventado
│   └── pedido.md             o pedido para a IA
└── tests/test_mapa.py
```

## 2. Desenho

```
processo.csv ──> ler (valida) ──> classificar (3 perguntas) ──> mapa.md
```

## 3. Construir

```bash
mkdir -p meu-mapa/kit meu-mapa/tests && cd meu-mapa && git init
```

Peça ao Claude Code ou ao Codex:

```
Crie kit/mapa.py só com a biblioteca padrão do Python. Ele lê um CSV com passo,entrada(fixa|livre),regra(sim|nao),erro_caro(sim|nao)
e gera uma tabela em Markdown: regra+fixa = MOTOR; regra+livre = IA LÊ + MOTOR DECIDE; sem regra = IA.
Se errar custa caro, a IA para no AL4 (você valida) e o motor pede conferência. Não chame IA nem rede.
Valide o CSV com mensagem que diz a linha. Crie tests/test_mapa.py com unittest para cada regra e cada erro.
```

O código de referência está em [kit/mapa.py](kit/mapa.py).

## 4. Testar

```bash
python3 -m unittest discover -s tests -v
python3 kit/mapa.py kit/processo-exemplo.csv
```

Esperado: todos os testes passam e o exemplo diz "3 de 7 passos não precisam de IA".

## 5. Usar no seu processo

Copie o CSV de exemplo, troque os passos e rode `python3 kit/mapa.py processo.csv -o mapa.md`.

## 6. Agendamento

Não há. O mapa roda quando o processo muda. As automações que você criar a partir dele é que ganham horário, teto e alarme.
