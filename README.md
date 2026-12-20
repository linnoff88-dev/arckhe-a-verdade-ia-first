# A verdade sobre IA First

[![A verdade sobre IA First](capa/capa.png)](https://linnoff88-dev.github.io/arckhe-a-verdade-ia-first/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

Um kit curto para quem acha que "IA First" é colocar tudo na IA. Não é: é pensar primeiro em como a inteligência artificial muda o processo, e depois pôr cada passo no lugar certo, seja um programa comum, a IA ou você. Traz o método IA no lugar certo, a escada AL1 a AL5 e um mapa que diz quem faz cada passo. Para quem toca um trabalho ou negócio. O mapa precisa de Python 3.

## 📖 Guia de uso

Guia completo: **https://linnoff88-dev.github.io/arckhe-a-verdade-ia-first/guia/**

## O que vem no kit

| Arquivo | Para quê |
|---|---|
| [kit/A-VERDADE.md](kit/A-VERDADE.md) | O que é IA First, o que não é, e as três perguntas |
| [kit/ESCADA.md](kit/ESCADA.md) | A importância da escada AL1 a AL5 |
| [kit/DOMINIO.md](kit/DOMINIO.md) | Por que dominar o terminal (o conceito, não a tela preta) |
| [kit/pedido.md](kit/pedido.md) | Pedido pronto para colar na IA |
| [kit/mapa.py](kit/mapa.py) | Lê o seu processo e diz quem faz cada passo |
| [PLAYBOOK.md](PLAYBOOK.md) | Construir o mapa da pasta vazia |

## O processo, do início ao fim

1. 🧠 **Escolher um processo** do seu trabalho que se repete toda semana.
2. 🧠 **Listar os passos** num CSV como o [kit/processo-exemplo.csv](kit/processo-exemplo.csv): `passo,entrada,regra,erro_caro`.
3. ⚙️ **Gerar o mapa:** `python3 kit/mapa.py processo.csv -o mapa.md`
4. 🧠 **Ler o mapa** e escolher um passo marcado como MOTOR para automatizar primeiro.
5. 🤖 **Construir com a IA no terminal:** cole o [pedido](kit/pedido.md) no Claude Code ou no Codex, na pasta do seu processo.
6. 🧠 **Conferir o domínio:** você sabe criar, rodar e administrar o que saiu? ([kit/DOMINIO.md](kit/DOMINIO.md))
7. 🧠 **Subir um degrau** só quando o atual ficou chato de tão certo ([kit/ESCADA.md](kit/ESCADA.md)).

🧠 você · ⚙️ script · 🤖 IA no terminal.

## Instalação técnica

Precisa de Python 3 (só a biblioteca padrão) e git. No Windows, o comando costuma ser `python` em vez de `python3`.

```bash
git clone https://github.com/linnoff88-dev/arckhe-a-verdade-ia-first
cd a-verdade-ia-first
python3 kit/mapa.py kit/processo-exemplo.csv
python3 -m unittest discover -s tests -v
```

O mapa não usa rede, chave nem IA. Ele é um ponto de partida: o custo real de cada passo e o risco do seu negócio quem sabe é você.
