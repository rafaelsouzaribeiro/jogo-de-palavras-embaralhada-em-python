from pathlib import Path

from classes.banco_de_palavras import BancoDePalavras
from factory.fabrica_embaralhadores import FabricaEmbaralhadores
from factory.fabrica_mencanica_do_jogo import FabricaMecanicaDoJogo
from interfaces.mecanica_do_jogo import MecanicaDoJogo

CAMINHO_PALAVRAS = Path(__file__).resolve().parent / "palavras.txt"

def main():
    banco = BancoDePalavras(CAMINHO_PALAVRAS)   
    fabrica = FabricaEmbaralhadores()
    mecanica = FabricaMecanicaDoJogo().get_mecanica()

    print(f"Palavras carregadas: {banco.get_quantidade()}")

    palavra = nova_palavra(banco, fabrica, mecanica)

    while not mecanica.fim_do_jogo():
        resposta = input("Qual é a palavra? ")

        if resposta.strip().casefold() == palavra.casefold():
            mecanica.pontuar()
            print(f"Você acertou! pontos: {mecanica.get_pontos()}")
            mecanica.zerar_tentativas_por_palavras()
            mecanica.incrementar_numeros_palavras()
            if not mecanica.fim_do_jogo():
                palavra = nova_palavra(banco, fabrica, mecanica)
        else:
            mecanica.incrementar_tentativas()
            print(f"Você errou! pontos: {mecanica.get_pontos()}")
            print(f"Tentativas nesta palavra: {mecanica.get_tentativas()} de {mecanica.get_tentativas_esperadas()}")
            print(f"Números de tentativas por palavras {mecanica.get_numeros_palavras()} de {mecanica.get_numero_total_palavras()}")

    print(f"Fim de jogo! Pontos: {mecanica.get_pontos()}")


def nova_palavra(banco: BancoDePalavras, fabrica: FabricaEmbaralhadores,
                  mecanica: MecanicaDoJogo):
    palavra = banco.sortear_palavra()
    embaralhador = fabrica.get_embaralhador()

    print()
    print(f"Nível: {embaralhador.get_nivel()}")
    print(f"Embaralhador usado: {type(embaralhador).__name__}")
    print(f"Palavra embaralhada: {embaralhador.embaralhar(palavra)}")
    print(f"Número total de palavras: {mecanica.get_tentativas()} de {mecanica.get_numero_total_palavras()}")
    print(f"Número de tentativa por palavra: {mecanica.get_numeros_palavras()} de {mecanica.get_tentativas_esperadas()}")

    return palavra
    

if __name__ == "__main__":
    main()