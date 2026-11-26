import pytest

from classes.embaralhador_invertido import EmbaralhadorInvertido
from interfaces.embaralhador import Nivel


@pytest.fixture
def embaralhador():
    return EmbaralhadorInvertido()


@pytest.mark.parametrize(
    ("palavra", "esperado"),
    [
        ("banana", "ananab"),
        ("futebol", "lobetuf"),
        ("ab", "ba"),
    ],
)
def test_inverte_a_palavra(embaralhador, palavra, esperado):
    assert embaralhador.embaralhar(palavra) == esperado


def test_preserva_acentos(embaralhador):
    assert embaralhador.embaralhar("ação") == "oãça"


def test_palindromo_fica_igual(embaralhador):
    assert embaralhador.embaralhar("arara") == "arara"


def test_inverter_duas_vezes_volta_ao_original(embaralhador):
    assert embaralhador.embaralhar(embaralhador.embaralhar("computador")) == "computador"


def test_nivel_facil(embaralhador):
    assert embaralhador.get_nivel() == Nivel.FACIL.value
