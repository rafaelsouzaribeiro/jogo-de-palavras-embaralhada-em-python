from abc import ABC, abstractmethod
from enum import Enum


class Nivel(Enum):
    FACIL = "FACIL"
    MEDIO = "MEDIO"
    DIFICIL = "DIFICIL"


class Embaralhador(ABC):

    @abstractmethod
    def embaralhar(self, palavra: str | None) -> str | None:
        ...

    @abstractmethod
    def get_nivel(self) -> str:
        ...
