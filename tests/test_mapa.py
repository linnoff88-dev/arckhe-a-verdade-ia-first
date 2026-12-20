import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "kit"))
import mapa  # noqa: E402


def roda(conteudo):
    with tempfile.TemporaryDirectory() as d:
        arq = Path(d) / "p.csv"
        arq.write_text(conteudo, encoding="utf-8")
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            cod = mapa.main([str(arq)])
    return cod, out.getvalue(), err.getvalue()


class Classificar(unittest.TestCase):
    def test_regra_fixa_e_dado_organizado_vai_para_o_motor(self):
        self.assertEqual(mapa.classificar("fixa", True, False)[:2], ("MOTOR", "sem IA"))

    def test_texto_solto_com_regra_a_ia_so_le(self):
        self.assertEqual(mapa.classificar("livre", True, False)[0], "IA LÊ + MOTOR DECIDE")

    def test_julgamento_vai_para_a_ia(self):
        for entrada in ("fixa", "livre"):
            self.assertEqual(mapa.classificar(entrada, False, False)[0], "IA")

    def test_erro_caro_para_no_al4(self):
        self.assertTrue(mapa.classificar("livre", False, True)[1].startswith("AL4"))
        self.assertTrue(mapa.classificar("livre", True, True)[1].startswith("AL4"))
        self.assertIn("você confere", mapa.classificar("fixa", True, True)[1])


class Arquivo(unittest.TestCase):
    def test_exemplo_do_kit(self):
        passos = mapa.ler(RAIZ / "kit/processo-exemplo.csv")
        self.assertIn("**3 de 7 passos não precisam de IA.**", mapa.montar(passos))

    def test_aceita_s_n_acento_e_bom(self):
        cod, out, _ = roda("\ufeffPasso,Entrada,Regra,Erro_caro\nSomar,FIXA,s,não\n")
        self.assertEqual(cod, 0)
        self.assertIn("| Somar | MOTOR |", out)

    def test_erros_sao_claros(self):
        casos = {
            "passo,entrada,regra\nx,fixa,sim\n": "faltam colunas",
            "passo,entrada,regra,erro_caro\n": "nenhum passo",
            "passo,entrada,regra,erro_caro\nx,outra,sim,nao\n": "entrada deve ser",
            "passo,entrada,regra,erro_caro\nx,fixa,talvez,nao\n": "sim ou nao",
            "passo,entrada,regra,erro_caro\nx,fixa,sim\n": "número de campos",
            "passo,entrada,regra,erro_caro\nVender, cobrar,fixa,sim,nao\n": "número de campos",
        }
        for conteudo, trecho in casos.items():
            cod, _, err = roda(conteudo)
            self.assertEqual(cod, 1, conteudo)
            self.assertIn(trecho, err)


if __name__ == "__main__":
    unittest.main()
