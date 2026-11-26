import pytest

from classes.embaralhador_troca_pares import EmbaralhadorTrocaPares
from interfaces.embaralhador import Nivel


@pytest.fixture
def embaralhador():
    return EmbaralhadorTrocaPares()


@pytest.mark.parametrize(
    ("palavra", "esperado"),
    [
        ("abcd", "badc"),
        ("ab", "ba"),
        ("futebol", "ufetobl"),
    ],
)
def test_troca_pares_vizinhos(embaralhador, palavra, esperado):
    assert embaralhador.embaralhar(palavra) == esperado


def test_tamanho_impar_mantem_ultima_letra(embaralhador):
    resultado = embaralhador.embaralhar("abc")
    assert resultado == "bac"
    assert resultado[-1] == "c"


def test_cada_letra_anda_no_maximo_uma_posicao(embaralhador):
    palavra = "processador"
    resultado = embaralhador.embaralhar(palavra)
    for i, letra in enumerate(resultado):
        vizinhas = palavra[max(0, i - 1): i + 2]
        assert letra in vizinhas


def test_trocar_duas_vezes_volta_ao_original(embaralhador):
    assert embaralhador.embaralhar(embaralhador.embaralhar("futebol")) == "futebol"


def test_nivel_medio(embaralhador):
    assert embaralhador.get_nivel() == Nivel.MEDIO.value
