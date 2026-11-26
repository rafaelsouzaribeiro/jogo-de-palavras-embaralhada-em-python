import random

from classes.embaralhador_aleatorio import EmbaralhadorAleatorio
from classes.embaralhador_invertido import EmbaralhadorInvertido
from classes.embaralhador_troca_pares import EmbaralhadorTrocaPares
from interfaces.embaralhador import Embaralhador


class FabricaEmbaralhadores:

    _OPCOES: tuple[type[Embaralhador], ...] = (
        EmbaralhadorAleatorio,
        EmbaralhadorInvertido,
        EmbaralhadorTrocaPares,
    )

    def __init__(self, rng: random.Random | None = None):
        self._random = rng or random.Random()

    def get_embaralhador(self) -> Embaralhador:
        return self._random.choice(self._OPCOES)()