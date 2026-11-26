import random

import pytest

from classes.mecanica_do_jogo3 import MecanicaDoJogo3
from classes.mecanica_do_jogo5 import MecanicaDoJogo5
from factory.fabrica_mencanica_do_jogo import FabricaMecanicaDoJogo
from interfaces.mecanica_do_jogo import MecanicaDoJogo

# (classe, total de palavras, tentativas por palavra)
MECANICAS = [(MecanicaDoJogo3, 3, 3), (MecanicaDoJogo5, 5, 5)]


@pytest.fixture(params=MECANICAS, ids=lambda p: p[0].__name__)
def caso(request):
    cls, palavras, tentativas = request.param
    return cls(), palavras, tentativas


def test_classe_abstrata_nao_pode_ser_instanciada():
    with pytest.raises(TypeError):
        MecanicaDoJogo()


def test_estado_inicial(caso):
    mecanica, palavras, tentativas = caso
    assert isinstance(mecanica, MecanicaDoJogo)
    assert mecanica.get_pontos() == 0
    assert mecanica.get_tentativas() == 0
    assert mecanica.get_numeros_palavras() == 0
    assert mecanica.get_numero_total_palavras() == palavras
    assert mecanica.get_tentativas_esperadas() == tentativas
    assert mecanica.fim_do_jogo() is False


def test_pontuar_soma_10(caso):
    mecanica, _, _ = caso
    mecanica.pontuar()
    mecanica.pontuar()
    assert mecanica.get_pontos() == 20


def test_errar_nao_tira_pontos(caso):
    mecanica, _, _ = caso
    mecanica.pontuar()
    mecanica.incrementar_tentativas()
    assert mecanica.get_pontos() == 10


def test_fim_ao_esgotar_tentativas(caso):
    mecanica, _, tentativas = caso
    for _ in range(tentativas - 1):
        mecanica.incrementar_tentativas()
    assert mecanica.fim_do_jogo() is False
    mecanica.incrementar_tentativas()
    assert mecanica.fim_do_jogo() is True


def test_fim_ao_completar_palavras(caso):
    mecanica, palavras, _ = caso
    for _ in range(palavras - 1):
        mecanica.incrementar_numeros_palavras()
    assert mecanica.fim_do_jogo() is False
    mecanica.incrementar_numeros_palavras()
    assert mecanica.fim_do_jogo() is True


def test_zerar_tentativas_ao_trocar_de_palavra(caso):
    mecanica, _, tentativas = caso
    for _ in range(tentativas - 1):
        mecanica.incrementar_tentativas()
    mecanica.zerar_tentativas_por_palavras()
    assert mecanica.get_tentativas() == 0
    assert mecanica.fim_do_jogo() is False


def test_partida_perfeita(caso):
    """Simula o fluxo do main.py acertando todas as palavras de primeira."""
    mecanica, palavras, _ = caso
    for _ in range(palavras):
        mecanica.pontuar()
        mecanica.zerar_tentativas_por_palavras()
        mecanica.incrementar_numeros_palavras()
    assert mecanica.fim_do_jogo() is True
    assert mecanica.get_pontos() == palavras * 10


def test_fabrica_retorna_mecanica():
    assert isinstance(FabricaMecanicaDoJogo().get_mecanica(), MecanicaDoJogo)


def test_fabrica_sorteia_as_duas_mecanicas():
    fabrica = FabricaMecanicaDoJogo(rng=random.Random(0))
    tipos = {type(fabrica.get_mecanica()) for _ in range(50)}
    assert tipos == {MecanicaDoJogo3, MecanicaDoJogo5}
