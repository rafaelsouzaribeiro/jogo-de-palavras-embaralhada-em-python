import random

from interfaces.embaralhador import Embaralhador, Nivel


class EmbaralhadorAleatorio(Embaralhador):
    MAX_TENTATIVAS = 10

    def embaralhar(self, palavra: str | None) -> str | None:
        if palavra is None or len(palavra) < 2:
            return palavra

        letras = list(palavra)
        resultado = palavra
        for _ in range(self.MAX_TENTATIVAS):
            random.shuffle(letras)
            resultado = "".join(letras)
            if resultado != palavra:
                break
        return resultado

    def get_nivel(self) -> str:
        return Nivel.DIFICIL.value
