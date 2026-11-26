from interfaces.embaralhador import Embaralhador, Nivel


class EmbaralhadorInvertido(Embaralhador):

    def embaralhar(self, palavra: str | None) -> str | None:
        if palavra is None:
            return None
        return palavra[::-1]

    def get_nivel(self) -> str:
        return Nivel.FACIL.value
