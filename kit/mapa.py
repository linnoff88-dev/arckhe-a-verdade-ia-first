#!/usr/bin/env python3
"""Mapa "IA no lugar certo": para cada passo do seu processo, diz quem faz.

Uso: python3 kit/mapa.py processo.csv [-o mapa.md]

CSV com cabeçalho: passo,entrada,regra,erro_caro
  entrada    fixa  (formulário, planilha, sistema)  | livre (texto solto, áudio, foto)
  regra      sim   (dá para escrever "se isto, então aquilo") | nao (precisa julgar)
  erro_caro  sim   (dinheiro, cliente, publicação, servidor) | nao

Não usa IA nem rede: a decisão é regra fixa, então é um motor comum.
"""
import argparse
import csv
import sys

COLUNAS = ("passo", "entrada", "regra", "erro_caro")


def sim_nao(valor, campo, linha):
    v = valor.strip().lower().replace("ã", "a")
    if v in ("sim", "s"):
        return True
    if v in ("nao", "n"):
        return False
    raise ValueError(f"linha {linha}: {campo} deve ser sim ou nao, veio {valor!r}")


def classificar(entrada, regra, erro_caro):
    """Devolve (quem faz, teto na escada, porquê)."""
    if regra and entrada == "fixa":
        quem, porque = "MOTOR", "regra fixa e dado organizado: programa comum resolve, sem IA"
    elif regra:
        quem, porque = "IA LÊ + MOTOR DECIDE", "a IA só transforma o texto solto em dado; a regra fica no programa"
    else:
        quem, porque = "IA", "precisa julgar: é aqui que a IA entra"
    if quem == "MOTOR":
        teto = "sem IA" if not erro_caro else "sem IA, você confere"
    elif erro_caro:
        teto = "AL4: a IA prepara, você valida"
    else:
        teto = "pode chegar ao AL5, com regra, teto e alarme"
    return quem, teto, porque


def ler(caminho):
    with open(caminho, newline="", encoding="utf-8-sig") as f:
        leitor = csv.DictReader(f)
        campos = [c.strip().lower() for c in (leitor.fieldnames or [])]
        faltam = [c for c in COLUNAS if c not in campos]
        if faltam:
            raise ValueError("faltam colunas no CSV: " + ", ".join(faltam))
        leitor.fieldnames = campos
        passos = []
        for n, linha in enumerate(leitor, start=2):
            if not any((v or "").strip() for v in linha.values() if isinstance(v, str)):
                continue
            if any(linha.get(c) is None for c in COLUNAS) or None in linha:
                raise ValueError(f"linha {n}: número de campos diferente do cabeçalho")
            nome = linha["passo"].strip()
            if not nome:
                raise ValueError(f"linha {n}: passo sem nome")
            entrada = linha["entrada"].strip().lower()
            if entrada not in ("fixa", "livre"):
                raise ValueError(f"linha {n}: entrada deve ser fixa ou livre, veio {entrada!r}")
            passos.append((nome, entrada,
                           sim_nao(linha["regra"], "regra", n),
                           sim_nao(linha["erro_caro"], "erro_caro", n)))
    if not passos:
        raise ValueError("o CSV não tem nenhum passo")
    return passos


def montar(passos):
    linhas = ["# Mapa: IA no lugar certo", "",
              "| Passo | Quem faz | Teto na escada | Por quê |", "|---|---|---|---|"]
    contagem = {}
    for nome, entrada, regra, erro_caro in passos:
        quem, teto, porque = classificar(entrada, regra, erro_caro)
        contagem[quem] = contagem.get(quem, 0) + 1
        linhas.append(f"| {nome.replace('|', '/')} | {quem} | {teto} | {porque} |")
    total = len(passos)
    sem_ia = contagem.get("MOTOR", 0)
    linhas += ["", f"**{sem_ia} de {total} passos não precisam de IA.** "
               "Comece por eles: são os mais baratos e os mais previsíveis.", "",
               "A IA pode coordenar os motores: chamar cada programa na hora certa "
               "e avisar você quando algo sai da regra.", ""]
    return "\n".join(linhas)


def main(argv=None):
    p = argparse.ArgumentParser(description="Diz quem faz cada passo: motor, IA ou os dois.")
    p.add_argument("csv")
    p.add_argument("-o", "--saida", help="grava o mapa neste arquivo")
    a = p.parse_args(argv)
    try:
        texto = montar(ler(a.csv))
        if a.saida:
            with open(a.saida, "w", encoding="utf-8") as f:
                f.write(texto)
            print(f"mapa gravado em {a.saida}")
        else:
            print(texto)
    except (OSError, ValueError) as e:
        print(f"erro: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
