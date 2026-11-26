import random

from classes.mecanica_do_jogo3 import MecanicaDoJogo3
from classes.mecanica_do_jogo5 import MecanicaDoJogo5
from interfaces.mecanica_do_jogo import MecanicaDoJogo


class FabricaMecanicaDoJogo:

    _OPCOES: tuple[type[MecanicaDoJogo], ...] = (
        MecanicaDoJogo3,
        MecanicaDoJogo5,
    )

    def __init__(self, rng: random.Random | None = None):
        self._random = rng or random.Random()

    def get_mecanica(self) -> MecanicaDoJogo:
        return self._random.choice(self._OPCOES)()
