from interfaces.mecanica_do_jogo import MecanicaDoJogo

class MecanicaDoJogo5(MecanicaDoJogo):
    

    def __init__(self):
        super().__init__(tentativas=5, numero_fixo_de_palavras=5)

    def fim_do_jogo(self):
        if (self.numeros_tentativas>=self.tentativas):
            self.jogo_terminado=True
        if(self.numeros_palavras>=self.numero_fixo_de_palavras):
            self.jogo_terminado=True    

        return self.jogo_terminado
  
    def pontuar(self):
        self.pontos=self.pontos+10

 
    def incrementar_tentativas(self):
       self.numeros_tentativas+=1


    def zerar_tentativas_por_palavras(self):
        self.numeros_tentativas=0

   
    def incrementar_numeros_palavras(self):
       self.numeros_palavras+=1


    def get_tentativas(self):
        return self.numeros_tentativas

   
    def get_tentativas_esperadas(self):
       return self.tentativas

  
    def get_numeros_palavras(self):
        return self.numeros_palavras


    def get_numero_total_palavras(self):
       return self.numero_fixo_de_palavras