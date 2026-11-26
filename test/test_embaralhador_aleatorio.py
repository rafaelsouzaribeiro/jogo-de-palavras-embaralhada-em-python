import random

import pytest

from classes.embaralhador_aleatorio import EmbaralhadorAleatorio
from interfaces.embaralhador import Nivel


@pytest.fixture
def embaralhador():
    return EmbaralhadorAleatorio()


@pytest.fixture(autouse=True)
def semente_fixa():
    """Deixa o random.shuffle previsível para os testes não falharem por acaso."""
    random.seed(1234)


@pytest.mark.parametrize("palavra", ["banana", "futebol", "computador", "ab"])
def test_resultado_diferente_do_original(embaralhador, palavra):
    assert embaralhador.embaralhar(palavra) != palavra


def test_varia_entre_chamadas(embaralhador):
    resultados = {embaralhador.embaralhar("computador") for _ in range(20)}
    assert len(resultados) > 1


def test_preserva_letras(embaralhador):
    assert sorted(embaralhador.embaralhar("dinossauro")) == sorted("dinossauro")


def test_palavra_com_letras_iguais_nao_entra_em_loop(embaralhador):
    # Impossível gerar algo diferente: deve desistir após MAX_TENTATIVAS.
    assert embaralhador.embaralhar("aaa") == "aaa"


def test_max_tentativas(embaralhador):
    assert embaralhador.MAX_TENTATIVAS == 10


def test_nivel_dificil(embaralhador):
    assert embaralhador.get_nivel() == Nivel.DIFICIL.value
