from interfaces.embaralhador import Embaralhador, Nivel


class EmbaralhadorTrocaPares(Embaralhador):

    def embaralhar(self, palavra: str | None) -> str | None:
        if palavra is None:
            return None

        letras = list(palavra)
        for i in range(0, len(letras) - 1, 2):
            letras[i], letras[i + 1] = letras[i + 1], letras[i]
        return "".join(letras)

    def get_nivel(self) -> str:
        return Nivel.MEDIO.value
