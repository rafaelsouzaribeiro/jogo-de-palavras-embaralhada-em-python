import random

from classes.embaralhador_aleatorio import EmbaralhadorAleatorio
from classes.embaralhador_invertido import EmbaralhadorInvertido
from classes.embaralhador_troca_pares import EmbaralhadorTrocaPares
from factory.fabrica_embaralhadores import FabricaEmbaralhadores
from interfaces.embaralhador import Embaralhador


def test_nunca_retorna_none():
    fabrica = FabricaEmbaralhadores()
    for _ in range(50):
        assert fabrica.get_embaralhador() is not None


def test_retorna_um_embaralhador():
    assert isinstance(FabricaEmbaralhadores().get_embaralhador(), Embaralhador)


def test_sorteia_os_tres_tipos():
    fabrica = FabricaEmbaralhadores(rng=random.Random(0))
    tipos = {type(fabrica.get_embaralhador()) for _ in range(100)}
    assert tipos == {EmbaralhadorInvertido, EmbaralhadorTrocaPares, EmbaralhadorAleatorio}


def test_cria_instancia_nova_a_cada_chamada():
    fabrica = FabricaEmbaralhadores(rng=random.Random(0))
    assert fabrica.get_embaralhador() is not fabrica.get_embaralhador()


def test_mesma_semente_mesma_sequencia():
    a = FabricaEmbaralhadores(rng=random.Random(42))
    b = FabricaEmbaralhadores(rng=random.Random(42))
    assert [type(a.get_embaralhador()) for _ in range(10)] == [
        type(b.get_embaralhador()) for _ in range(10)
    ]
