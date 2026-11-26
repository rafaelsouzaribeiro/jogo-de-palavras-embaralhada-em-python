"""Regras que TODO embaralhador deve cumprir (teste de contrato).

Para testar um novo embaralhador, basta adicioná-lo à lista EMBARALHADORES.
"""
import pytest

from classes.embaralhador_aleatorio import EmbaralhadorAleatorio
from classes.embaralhador_invertido import EmbaralhadorInvertido
from classes.embaralhador_troca_pares import EmbaralhadorTrocaPares
from interfaces.embaralhador import Embaralhador, Nivel

EMBARALHADORES = [EmbaralhadorInvertido, EmbaralhadorTrocaPares, EmbaralhadorAleatorio]


@pytest.fixture(params=EMBARALHADORES, ids=lambda cls: cls.__name__)
def embaralhador(request):
    return request.param()


def test_eh_um_embaralhador(embaralhador):
    assert isinstance(embaralhador, Embaralhador)


def test_interface_nao_pode_ser_instanciada():
    with pytest.raises(TypeError):
        Embaralhador()


@pytest.mark.parametrize("palavra", ["banana", "futebol", "computador", "ação", "aa", "ab"])
def test_mantem_tamanho(embaralhador, palavra):
    assert len(embaralhador.embaralhar(palavra)) == len(palavra)


@pytest.mark.parametrize("palavra", ["banana", "futebol", "computador", "ação", "herança"])
def test_mantem_as_mesmas_letras(embaralhador, palavra):
    assert sorted(embaralhador.embaralhar(palavra)) == sorted(palavra)


def test_none_devolve_none(embaralhador):
    assert embaralhador.embaralhar(None) is None


def test_palavra_vazia(embaralhador):
    assert embaralhador.embaralhar("") == ""


def test_uma_letra(embaralhador):
    assert embaralhador.embaralhar("a") == "a"


def test_letras_repetidas(embaralhador):
    assert embaralhador.embaralhar("aaaa") == "aaaa"


def test_devolve_string(embaralhador):
    assert isinstance(embaralhador.embaralhar("python"), str)


def test_nivel_valido(embaralhador):
    assert embaralhador.get_nivel() in {n.value for n in Nivel}
