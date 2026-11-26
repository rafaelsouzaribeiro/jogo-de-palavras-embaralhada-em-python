import random
from pathlib import Path

import pytest

from classes.banco_de_palavras import BancoDePalavras

ARQUIVO_REAL = Path(__file__).resolve().parent.parent / "palavras.txt"


@pytest.fixture
def arquivo(tmp_path):
    caminho = tmp_path / "palavras.txt"
    caminho.write_text("casa\nbola\nherança\n", encoding="utf-8")
    return caminho


def test_carrega_palavras(arquivo):
    banco = BancoDePalavras(arquivo)
    assert banco.get_quantidade() == 3
    assert banco.get_palavras() == ("casa", "bola", "herança")


def test_aceita_str_ou_path(arquivo):
    assert BancoDePalavras(str(arquivo)).get_palavras() == BancoDePalavras(arquivo).get_palavras()


def test_ignora_linhas_vazias_e_espacos(tmp_path):
    caminho = tmp_path / "p.txt"
    caminho.write_text("casa\n\n   \n  bola  \n", encoding="utf-8")
    assert BancoDePalavras(caminho).get_palavras() == ("casa", "bola")


def test_arquivo_vazio_lanca_value_error(tmp_path):
    caminho = tmp_path / "vazio.txt"
    caminho.write_text("\n\n", encoding="utf-8")
    with pytest.raises(ValueError):
        BancoDePalavras(caminho)


def test_arquivo_inexistente_lanca_file_not_found(tmp_path):
    with pytest.raises(FileNotFoundError):
        BancoDePalavras(tmp_path / "nao_existe.txt")


def test_sorteia_palavra_do_banco(arquivo):
    banco = BancoDePalavras(arquivo)
    for _ in range(20):
        assert banco.sortear_palavra() in banco.get_palavras()


def test_rng_injetado_torna_sorteio_previsivel(arquivo):
    a = BancoDePalavras(arquivo, rng=random.Random(7))
    b = BancoDePalavras(arquivo, rng=random.Random(7))
    assert [a.sortear_palavra() for _ in range(10)] == [b.sortear_palavra() for _ in range(10)]


def test_get_palavras_devolve_tupla_imutavel(arquivo):
    palavras = BancoDePalavras(arquivo).get_palavras()
    assert isinstance(palavras, tuple)


def test_arquivo_real_do_projeto():
    banco = BancoDePalavras(ARQUIVO_REAL)
    assert banco.get_quantidade() > 0
