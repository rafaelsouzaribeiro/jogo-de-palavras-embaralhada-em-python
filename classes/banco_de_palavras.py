import random
from pathlib import Path


class BancoDePalavras:

    def __init__(self, caminho_arquivo: str | Path, rng: random.Random | None = None) -> None:
        caminho = Path(caminho_arquivo)
        linhas = caminho.read_text(encoding="utf-8").splitlines()

        self._palavras: list[str] = [linha.strip() for linha in linhas if linha.strip()]
        self._random = rng or random.Random()

        if not self._palavras:
            raise ValueError(f"O arquivo não contém palavras: {caminho}")

    def sortear_palavra(self) -> str:
        return self._random.choice(self._palavras)

    def get_quantidade(self) -> int:
        return len(self._palavras)

    def get_palavras(self) -> tuple[str, ...]:
        return tuple(self._palavras)