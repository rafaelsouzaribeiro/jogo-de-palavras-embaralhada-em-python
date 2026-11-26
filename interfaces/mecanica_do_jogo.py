from abc import ABC, abstractmethod

class MecanicaDoJogo(ABC):
    def __init__(self, pontos=0, tentativas=0, numeros_tentativas=0,
                 numero_fixo_de_palavras=0, numeros_palavras=0,
                 jogo_terminado=False):
        self.pontos = pontos
        self.tentativas = tentativas
        self.numeros_tentativas = numeros_tentativas
        self.numero_fixo_de_palavras = numero_fixo_de_palavras
        self.numeros_palavras = numeros_palavras
        self.jogo_terminado = jogo_terminado

    @abstractmethod
    def fim_do_jogo(self): pass

    @abstractmethod
    def pontuar(self): pass

    @abstractmethod
    def incrementar_tentativas(self): pass

    @abstractmethod
    def zerar_tentativas_por_palavras(self): pass

    @abstractmethod
    def incrementar_numeros_palavras(self): pass

    @abstractmethod
    def get_tentativas(self): pass

    @abstractmethod
    def get_tentativas_esperadas(self): pass

    @abstractmethod
    def get_numeros_palavras(self): pass

    @abstractmethod
    def get_numero_total_palavras(self): pass

    def get_pontos(self):
        return self.pontos