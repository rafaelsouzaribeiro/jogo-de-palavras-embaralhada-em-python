# 🔤 Jogo das Palavras Embaralhadas (Python) COM OOP

Jogo em **Python 3**, jogado no terminal. O programa sorteia uma palavra de um arquivo de texto, embaralha as letras e o jogador tenta descobrir qual é a palavra original.

A cada rodada, a forma de embaralhar (e o nível de dificuldade) é sorteada. As regras da partida (quantas palavras, quantas tentativas e como pontuar) são definidas pela **mecânica de jogo**, também sorteada no início.

---

## 📋 Índice

- [Como jogar](#-como-jogar)
- [Exemplo de execução](#️-exemplo-de-execução)
- [Estrutura do projeto](#-estrutura-do-projeto)
- [Como cada classe se comporta](#-como-cada-classe-se-comporta)
- [Embaralhadores e níveis](#-embaralhadores-e-níveis)
- [Mecânicas do jogo](#️-mecânicas-do-jogo)
- [Padrões de projeto utilizados](#-padrões-de-projeto-utilizados)
- [Princípios SOLID](#-princípios-solid)
- [Recursos do Python utilizados](#-recursos-do-python-utilizados)
- [Como executar](#️-como-executar)
- [Testes unitários](#-testes-unitários)
- [Como estender o jogo](#-como-estender-o-jogo)
- [Problemas comuns](#️-problemas-comuns)
- [UML](#-uml)

---

## 🎮 Como jogar

1. O jogo mostra a palavra embaralhada, o nível de dificuldade e o embaralhador usado.
2. Digite a palavra que você acha que é a correta.
3. **Acertou?** Ganha 10 pontos e passa para a próxima palavra.
4. **Errou?** Perde uma tentativa daquela palavra.
5. O jogo termina quando você completa todas as palavras ou esgota as tentativas de uma palavra.

> A resposta não diferencia maiúsculas de minúsculas e ignora espaços nas pontas:
> `resposta.strip().casefold() == palavra.casefold()`

---

## 🖥️ Exemplo de execução

```text
$ python3 main.py
Palavras carregadas: 25

Nível: DIFICIL
Embaralhador usado: EmbaralhadorAleatorio
Palavra embaralhada: ljaean
Número total de palavras: 0 de 3
Número de tentativa por palavra: 0 de 3
Qual é a palavra? janela
Você acertou! pontos: 10

Nível: MEDIO
Embaralhador usado: EmbaralhadorTrocaPares
Palavra embaralhada: rpcoseasodr
Número total de palavras: 0 de 3
Número de tentativa por palavra: 1 de 3
Qual é a palavra? processador
Você acertou! pontos: 20

Nível: MEDIO
Embaralhador usado: EmbaralhadorTrocaPares
Palavra embaralhada: boejot
Número total de palavras: 0 de 3
Número de tentativa por palavra: 2 de 3
Qual é a palavra? xyz
Você errou! pontos: 20
Tentativas nesta palavra: 1 de 3
Números de tentativas por palavras 2 de 3
Qual é a palavra? xyz
Você errou! pontos: 20
Tentativas nesta palavra: 2 de 3
Números de tentativas por palavras 2 de 3
Qual é a palavra? xyz
Você errou! pontos: 20
Tentativas nesta palavra: 3 de 3
Números de tentativas por palavras 2 de 3
Fim de jogo! Pontos: 20
```

Nesta partida foi sorteada a `MecanicaDoJogo3` (3 palavras, 3 tentativas). O jogador acertou `janela` (+10) e `processador` (+10) e depois esgotou as 3 tentativas em `objeto`, encerrando o jogo com **20 pontos**.

---

## 📁 Estrutura do projeto

```text
palavras-embaralhadas-jogo/
├── main.py                              # ponto de entrada: monta os objetos e roda o laço do jogo
│
├── interfaces/                          # abstrações (contratos)
│   ├── embaralhador.py                  # ABC Embaralhador + Enum Nivel
│   └── mecanica_do_jogo.py              # ABC MecanicaDoJogo (estado comum + métodos abstratos)
│
├── classes/                             # implementações concretas
│   ├── banco_de_palavras.py             # lê o arquivo e sorteia palavras
│   ├── embaralhador_invertido.py        # nível FACIL
│   ├── embaralhador_troca_pares.py      # nível MEDIO
│   ├── embaralhador_aleatorio.py        # nível DIFICIL
│   ├── mecanica_do_jogo3.py             # partida com 3 palavras / 3 tentativas
│   └── mecanica_do_jogo5.py             # partida com 5 palavras / 5 tentativas
│
├── factory/                             # fábricas
│   ├── fabrica_embaralhadores.py        # sorteia um embaralhador
│   └── fabrica_mencanica_do_jogo.py     # sorteia a mecânica
│
├── test/                                # testes unitários (pytest)
│
├── palavras.txt                         # banco de palavras (uma por linha, UTF-8)
└── README.md
```

> ℹ️ As pastas não têm `__init__.py`. Desde o Python 3.3 elas funcionam como *namespace packages*, então `from classes.banco_de_palavras import BancoDePalavras` funciona desde que você rode o jogo **a partir da raiz do projeto**.

### Responsabilidade de cada classe

| Classe | Arquivo | Tipo | Responsabilidade |
|---|---|---|---|
| `main()` / `nova_palavra()` | `main.py` | funções | Monta os objetos, lê as respostas e controla o laço do jogo |
| `BancoDePalavras` | `classes/banco_de_palavras.py` | classe | Lê `palavras.txt` (UTF-8), descarta linhas vazias e sorteia palavras |
| `Nivel` | `interfaces/embaralhador.py` | `Enum` | Os níveis `FACIL`, `MEDIO` e `DIFICIL` |
| `Embaralhador` | `interfaces/embaralhador.py` | ABC (interface) | Contrato: `embaralhar(palavra)` e `get_nivel()` |
| `EmbaralhadorInvertido` / `TrocaPares` / `Aleatorio` | `classes/` | classes | Algoritmos de embaralhamento (estratégias) |
| `FabricaEmbaralhadores` | `factory/fabrica_embaralhadores.py` | fábrica | Devolve um `Embaralhador` aleatório |
| `MecanicaDoJogo` | `interfaces/mecanica_do_jogo.py` | ABC | Guarda pontos, tentativas e contagem de palavras; define os métodos que toda mecânica deve ter |
| `MecanicaDoJogo3` / `MecanicaDoJogo5` | `classes/` | classes | Regras de cada modo de jogo |
| `FabricaMecanicaDoJogo` | `factory/fabrica_mencanica_do_jogo.py` | fábrica | Devolve a `MecanicaDoJogo` da partida |

---

### `main.py`: o fluxo do jogo

```text
main()
 ├─ BancoDePalavras(palavras.txt)
 ├─ FabricaEmbaralhadores()
 ├─ FabricaMecanicaDoJogo().get_mecanica()
 ├─ nova_palavra()  → sorteia palavra + embaralhador e mostra na tela
 └─ while not mecanica.fim_do_jogo():
       resposta = input(...)
       acertou? → pontuar, zerar tentativas, incrementar palavras, nova_palavra()
       errou?   → incrementar_tentativas
```

O caminho do arquivo é calculado a partir do próprio `main.py`, então o jogo encontra `palavras.txt` mesmo que você o execute de outra pasta:

```python
CAMINHO_PALAVRAS = Path(__file__).resolve().parent / "palavras.txt"
```

---

## 🔀 Embaralhadores e níveis

| Nível | Embaralhador | Algoritmo | Exemplo (`futebol`) |
|---|---|---|---|
| 🟢 `FACIL` | `EmbaralhadorInvertido` | Inverte a ordem das letras (`palavra[::-1]`) | `lobetuf` |
| 🟡 `MEDIO` | `EmbaralhadorTrocaPares` | Troca cada par de letras vizinhas | `ufetobl` |
| 🔴 `DIFICIL` | `EmbaralhadorAleatorio` | Permuta as letras aleatoriamente (`random.shuffle`) | `bfoteul` |

O nível é definido por um `Enum` no mesmo módulo da interface:

```python
from abc import ABC, abstractmethod
from enum import Enum


class Nivel(Enum):
    FACIL = "FACIL"
    MEDIO = "MEDIO"
    DIFICIL = "DIFICIL"


class Embaralhador(ABC):

    @abstractmethod
    def embaralhar(self, palavra: str | None) -> str | None: ...

    @abstractmethod
    def get_nivel(self) -> str: ...
```

---

## ⚙️ Mecânicas do jogo

| Mecânica | Palavras por partida | Tentativas por palavra | Pontos por acerto |
|---|---|---|---|
| `MecanicaDoJogo3` | 3 | 3 | 10 |
| `MecanicaDoJogo5` | 5 | 5 | 10 |

**O jogo termina quando:**
- o jogador completa todas as palavras da partida; **ou**
- esgota as tentativas de uma palavra.

A classe abstrata concentra os atributos no `__init__`, e as subclasses só passam a configuração:

```python
class MecanicaDoJogo3(MecanicaDoJogo):

    def __init__(self):
        super().__init__(tentativas=3, numero_fixo_de_palavras=3)
```

> ⚠️ Sempre chame `super().__init__(...)` no construtor da subclasse. Sem isso, os atributos `pontos`, `tentativas` etc. não são criados e o jogo quebra com `AttributeError`.

---

## 🧩 Padrões de projeto utilizados

| Padrão | Onde | Benefício |
|---|---|---|
| **Strategy** | `Embaralhador` e suas 3 implementações | Troca o algoritmo de embaralhamento sem mudar quem o usa |
| **Simple Factory** | `FabricaEmbaralhadores`, `FabricaMecanicaDoJogo` | O `main.py` não precisa conhecer as classes concretas, só as abstrações |
| **Template / Herança** | `MecanicaDoJogo` (ABC) | Estado e `get_pontos()` ficam em um só lugar; as subclasses definem as regras |
| **Injeção de dependência** | parâmetro `rng` em `BancoDePalavras` e nas fábricas | Permite passar um `random.Random(seed)` e ter resultados previsíveis nos testes |

Exemplo do Strategy em ação, em `nova_palavra()`:

```python
embaralhador = fabrica.get_embaralhador()   # pode ser qualquer um dos 3
embaralhador.embaralhar(palavra)            # o main.py não sabe (nem precisa saber) qual é
```

---

## 🧱 Princípios SOLID

| Princípio | Como aparece no projeto |
|---|---|
| **S** (Responsabilidade Única) | Cada classe faz uma coisa: `BancoDePalavras` só cuida das palavras, cada `Embaralhador` só embaralha, cada `MecanicaDoJogo` só controla regras e placar, e as fábricas só criam objetos. |
| **O** (Aberto/Fechado) | Para um novo embaralhador ou mecânica, basta criar uma classe e adicioná-la à tupla `_OPCOES` da fábrica. O `main.py` não muda. |
| **L** (Substituição de Liskov) | Qualquer `Embaralhador` ou `MecanicaDoJogo` pode ser usado no lugar de outro. Todas as subclasses respeitam o mesmo contrato (mesmos métodos, mesmos tipos de retorno). |
| **I** (Segregação de Interface) | `Embaralhador` é uma interface pequena, com só 2 métodos. Ninguém é obrigado a implementar o que não usa. |
| **D** (Inversão de Dependência) | O `main.py` depende das abstrações `Embaralhador` e `MecanicaDoJogo` (veja a *type hint* em `nova_palavra(..., mecanica: MecanicaDoJogo)`), nunca das classes concretas. O `rng` também é injetado em vez de criado à força. |

---

## 🐍 Recursos do Python utilizados

| Recurso | Onde | Para quê |
|---|---|---|
| `abc.ABC` e `@abstractmethod` | `interfaces/` | Equivalente às interfaces e classes abstratas do Java |
| `enum.Enum` | `Nivel` | Conjunto fixo de níveis |
| `pathlib.Path` | `main.py`, `BancoDePalavras` | Caminhos de arquivo independentes do sistema operacional |
| *Type hints* (`str \| None`, `tuple[str, ...]`) | em todo o projeto | Documentação e checagem com ferramentas como `mypy` (exige **Python 3.10+**) |
| *Slicing* `[::-1]` | `EmbaralhadorInvertido` | Inverter a string |
| *Tuple unpacking* `a, b = b, a` | `EmbaralhadorTrocaPares` | Trocar duas letras sem variável auxiliar |
| `random.Random` | `BancoDePalavras`, fábricas | Gerador de números aleatórios próprio, que pode ser injetado |
| `str.casefold()` | `main.py` | Comparação sem diferenciar maiúsculas e minúsculas (mais robusta que `lower()`) |
| `if __name__ == "__main__":` | `main.py` | Só roda o jogo quando o arquivo é executado diretamente, e não quando é importado |

---

## ▶️ Como executar

### Pré-requisitos

- **Python 3.10** ou superior (por causa da sintaxe `str | None`)

```bash
python3 --version
```

Não há dependências externas; só a biblioteca padrão.

### Rodando o jogo

Na raiz do projeto:

```bash
cd palavras-embaralhadas-jogo
python3 main.py
```

No Windows, use `python main.py` ou `py main.py`.

Para sair no meio da partida, pressione **Ctrl + C**.

### Ambiente virtual (opcional)

Só é necessário se você for instalar ferramentas como o `pytest`:

```bash
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
```

### Arquivo de palavras

O arquivo `palavras.txt` fica na **raiz do projeto** (mesma pasta do `main.py`), em **UTF-8**, com **uma palavra por linha**:

```text
python
computador
teclado
monitor
```

### Pelo VS Code

1. Abra a pasta `palavras-embaralhadas-jogo` (**File → Open Folder**).
2. Selecione o interpretador Python 3.10+ (**Ctrl/Cmd + Shift + P → Python: Select Interpreter**).
3. Abra `main.py` e clique em **▶ Run Python File**, ou use o terminal integrado: `python3 main.py`.

---

## ✅ Testes unitários

Os testes usam **pytest** e ficam na pasta `test/`. São **109 casos de teste** (o pytest conta separadamente cada combinação de parâmetros), e todos passam.

### Estrutura

```text
test/
├── conftest.py                       # adiciona a raiz do projeto ao sys.path
├── test_embaralhador_contrato.py     # 55 casos: regras que TODO embaralhador deve cumprir
├── test_embaralhador_invertido.py    #  7 casos
├── test_embaralhador_troca_pares.py  #  7 casos
├── test_embaralhador_aleatorio.py    #  9 casos
├── test_fabrica_embaralhadores.py    #  5 casos
├── test_banco_de_palavras.py         #  9 casos
└── test_mecanica_do_jogo.py          # 17 casos: MecanicaDoJogo3/5 + FabricaMecanicaDoJogo
```

O `conftest.py` é carregado automaticamente pelo pytest antes dos testes. Ele coloca a raiz do projeto no `sys.path` para que os imports funcionem dentro de `test/`:

```python
import sys
from pathlib import Path

RAIZ_DO_PROJETO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ_DO_PROJETO))
```

### `test_embaralhador_contrato.py`: o contrato da interface

Cada teste roda **3 vezes**, uma para cada embaralhador, graças à fixture parametrizada:

```python
EMBARALHADORES = [EmbaralhadorInvertido, EmbaralhadorTrocaPares, EmbaralhadorAleatorio]


@pytest.fixture(params=EMBARALHADORES, ids=lambda cls: cls.__name__)
def embaralhador(request):
    return request.param()
```

| Teste | O que garante |
|---|---|
| `test_eh_um_embaralhador` | Toda implementação é uma instância de `Embaralhador` |
| `test_interface_nao_pode_ser_instanciada` | A ABC `Embaralhador()` lança `TypeError` |
| `test_mantem_tamanho` | O resultado tem o mesmo tamanho da palavra |
| `test_mantem_as_mesmas_letras` | `sorted(resultado) == sorted(palavra)`, inclusive com acentos (`ação`, `herança`) |
| `test_none_devolve_none` | `embaralhar(None)` devolve `None` sem erro |
| `test_palavra_vazia` / `test_uma_letra` | `""` e `"a"` voltam iguais |
| `test_letras_repetidas` | `"aaaa"` volta igual |
| `test_devolve_string` | O retorno é `str` |
| `test_nivel_valido` | `get_nivel()` é um dos valores do `Enum Nivel` |

> É o princípio de **Liskov** na prática: se um embaralhador novo passar no contrato, ele pode substituir qualquer outro no jogo.

### `test_embaralhador_invertido.py`

| Teste | O que garante |
|---|---|
| `test_inverte_a_palavra` | `banana → ananab`, `futebol → lobetuf`, `ab → ba` |
| `test_preserva_acentos` | `ação → oãça` |
| `test_palindromo_fica_igual` | `arara → arara` |
| `test_inverter_duas_vezes_volta_ao_original` | Inverter 2× devolve a palavra original |
| `test_nivel_facil` | Nível `FACIL` |

### `test_embaralhador_troca_pares.py`

| Teste | O que garante |
|---|---|
| `test_troca_pares_vizinhos` | `abcd → badc`, `ab → ba`, `futebol → ufetobl` |
| `test_tamanho_impar_mantem_ultima_letra` | `abc → bac` (o `c` fica no lugar) |
| `test_cada_letra_anda_no_maximo_uma_posicao` | Cada letra só pode ir para a posição vizinha |
| `test_trocar_duas_vezes_volta_ao_original` | Trocar 2× devolve a palavra original |
| `test_nivel_medio` | Nível `MEDIO` |

### `test_embaralhador_aleatorio.py`

Uma fixture `autouse=True` fixa a semente do `random` antes de cada teste. Assim, um teste nunca falha "por azar":

```python
@pytest.fixture(autouse=True)
def semente_fixa():
    random.seed(1234)
```

| Teste | O que garante |
|---|---|
| `test_resultado_diferente_do_original` | O resultado é diferente da palavra (`banana`, `futebol`, `computador`, `ab`) |
| `test_varia_entre_chamadas` | 20 chamadas geram resultados diferentes entre si |
| `test_preserva_letras` | As letras de `dinossauro` são mantidas |
| `test_palavra_com_letras_iguais_nao_entra_em_loop` | `"aaa"` não trava: desiste após `MAX_TENTATIVAS` |
| `test_max_tentativas` | `MAX_TENTATIVAS == 10` |
| `test_nivel_dificil` | Nível `DIFICIL` |

### `test_fabrica_embaralhadores.py`

| Teste | O que garante |
|---|---|
| `test_nunca_retorna_none` | 50 chamadas, nenhuma devolve `None` |
| `test_retorna_um_embaralhador` | O retorno é um `Embaralhador` |
| `test_sorteia_os_tres_tipos` | Em 100 sorteios aparecem os 3 tipos |
| `test_cria_instancia_nova_a_cada_chamada` | Cada chamada cria um objeto novo |
| `test_mesma_semente_mesma_sequencia` | Duas fábricas com `random.Random(42)` sorteiam a mesma sequência |

### `test_banco_de_palavras.py`

Usa a fixture `tmp_path` do pytest para criar arquivos temporários, sem tocar no `palavras.txt` real:

```python
@pytest.fixture
def arquivo(tmp_path):
    caminho = tmp_path / "palavras.txt"
    caminho.write_text("casa\nbola\nherança\n", encoding="utf-8")
    return caminho
```

| Teste | O que garante |
|---|---|
| `test_carrega_palavras` | Lê as 3 palavras em UTF-8, na ordem |
| `test_aceita_str_ou_path` | O caminho pode ser `str` ou `Path` |
| `test_ignora_linhas_vazias_e_espacos` | Linhas em branco somem e os espaços nas pontas são removidos |
| `test_arquivo_vazio_lanca_value_error` | Arquivo sem palavras lança `ValueError` |
| `test_arquivo_inexistente_lanca_file_not_found` | Arquivo que não existe lança `FileNotFoundError` |
| `test_sorteia_palavra_do_banco` | A palavra sorteada sempre pertence ao banco |
| `test_rng_injetado_torna_sorteio_previsivel` | Mesma semente, mesma sequência de palavras |
| `test_get_palavras_devolve_tupla_imutavel` | `get_palavras()` devolve uma `tuple` |
| `test_arquivo_real_do_projeto` | O `palavras.txt` do projeto existe e tem palavras |

### `test_mecanica_do_jogo.py`

Os testes rodam para as **duas mecânicas**, cada uma com seus valores esperados:

```python
# (classe, total de palavras, tentativas por palavra)
MECANICAS = [(MecanicaDoJogo3, 3, 3), (MecanicaDoJogo5, 5, 5)]
```

| Teste | O que garante |
|---|---|
| `test_classe_abstrata_nao_pode_ser_instanciada` | `MecanicaDoJogo()` lança `TypeError` |
| `test_estado_inicial` | Começa com 0 pontos, 0 tentativas, 0 palavras e sem fim de jogo |
| `test_pontuar_soma_10` | Dois acertos dão 20 pontos |
| `test_errar_nao_tira_pontos` | Errar não diminui a pontuação |
| `test_fim_ao_esgotar_tentativas` | O jogo só termina no último erro permitido |
| `test_fim_ao_completar_palavras` | O jogo só termina na última palavra |
| `test_zerar_tentativas_ao_trocar_de_palavra` | Os erros voltam a 0 na palavra seguinte |
| `test_partida_perfeita` | Simula o fluxo do `main.py` acertando tudo de primeira |
| `test_fabrica_retorna_mecanica` | `FabricaMecanicaDoJogo` devolve uma `MecanicaDoJogo` |
| `test_fabrica_sorteia_as_duas_mecanicas` | Em 50 sorteios aparecem `MecanicaDoJogo3` e `MecanicaDoJogo5` |

### Técnicas de teste usadas

| Técnica | Para quê |
|---|---|
| `@pytest.fixture(params=...)` | Rodar o mesmo teste para cada embaralhador ou mecânica (teste de contrato) |
| `@pytest.mark.parametrize` | Vários pares entrada/saída em um único teste |
| `@pytest.fixture(autouse=True)` | Preparar algo antes de cada teste sem precisar pedir a fixture |
| `tmp_path` | Arquivos temporários, apagados ao fim do teste |
| `random.Random(seed)` injetado | Tornar o aleatório previsível |
| `pytest.raises` | Verificar que o erro certo é lançado |

### Rodando os testes

Instale o pytest (de preferência em um ambiente virtual):

```bash
cd palavras-embaralhadas-jogo
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install pytest
```

Execute:

```bash
python3 -m pytest test                                    # todos, resumido
python3 -m pytest test -v                                 # todos, um por linha
python3 -m pytest test/test_embaralhador_invertido.py -v  # só um arquivo
python3 -m pytest test -k troca_pares                     # só os testes com "troca_pares" no nome
python3 -m pytest test -x                                 # para no primeiro erro
```

Saída esperada:

```text
$ python3 -m pytest test
........................................................................ [ 66%]
.....................................                                    [100%]
109 passed in 0.05s
```

Com `-v`, cada caso aparece com seus parâmetros entre colchetes:

```text
$ python3 -m pytest test/test_embaralhador_invertido.py -v
test/test_embaralhador_invertido.py::test_inverte_a_palavra[banana-ananab] PASSED [ 14%]
test/test_embaralhador_invertido.py::test_inverte_a_palavra[futebol-lobetuf] PASSED [ 28%]
test/test_embaralhador_invertido.py::test_inverte_a_palavra[ab-ba] PASSED [ 42%]
test/test_embaralhador_invertido.py::test_preserva_acentos PASSED        [ 57%]
test/test_embaralhador_invertido.py::test_palindromo_fica_igual PASSED   [ 71%]
test/test_embaralhador_invertido.py::test_inverter_duas_vezes_volta_ao_original PASSED [ 85%]
test/test_embaralhador_invertido.py::test_nivel_facil PASSED             [100%]

============================== 7 passed in 0.01s ===============================
```

**No VS Code:** aba **Testing** (ícone de frasco) → **Configure Python Tests** → **pytest** → pasta `test`. Depois é só clicar em ▶ ao lado de cada teste.

### Testando um novo embaralhador ou mecânica

Não é preciso escrever testes do zero. Basta adicionar a nova classe à lista do contrato:

```python
# test/test_embaralhador_contrato.py
EMBARALHADORES = [EmbaralhadorInvertido, EmbaralhadorTrocaPares, EmbaralhadorAleatorio, MeuEmbaralhador]

# test/test_mecanica_do_jogo.py
MECANICAS = [(MecanicaDoJogo3, 3, 3), (MecanicaDoJogo5, 5, 5), (MecanicaDoJogo7, 7, 7)]
```

Todos os testes de contrato passam a valer para ela automaticamente.

---

## 🧩 Como estender o jogo

### Novo embaralhador

1. Crie `classes/embaralhador_espelho.py`:

   ```python
   from interfaces.embaralhador import Embaralhador, Nivel


   class EmbaralhadorEspelho(Embaralhador):
       """Inverte cada metade da palavra separadamente."""

       def embaralhar(self, palavra: str | None) -> str | None:
           if palavra is None:
               return None
           meio = len(palavra) // 2
           return palavra[:meio][::-1] + palavra[meio:][::-1]

       def get_nivel(self) -> str:
           return Nivel.MEDIO.value
   ```

2. Registre-o em `factory/fabrica_embaralhadores.py`:

   ```python
   _OPCOES = (
       EmbaralhadorAleatorio,
       EmbaralhadorInvertido,
       EmbaralhadorTrocaPares,
       EmbaralhadorEspelho,   # novo
   )
   ```

Pronto: o `main.py` não muda (princípio **Aberto/Fechado**).

### Nova mecânica

Crie uma subclasse de `MecanicaDoJogo`, chame `super().__init__(tentativas=..., numero_fixo_de_palavras=...)`, implemente os métodos abstratos e adicione-a a `_OPCOES` em `FabricaMecanicaDoJogo`.


---

## 🛠️ Problemas comuns

### `ModuleNotFoundError: No module named 'classes'`

Você executou um arquivo de dentro de uma subpasta (por exemplo `python3 classes/banco_de_palavras.py`) ou abriu o REPL fora da raiz.

**Solução:** rode sempre a partir da raiz do projeto:

```bash
cd palavras-embaralhadas-jogo
python3 main.py
```

### `TypeError: unsupported operand type(s) for |: 'type' and 'NoneType'`

Sua versão do Python é anterior à 3.10, que não aceita `str | None` nas *type hints*.

**Solução:** instale o Python 3.10+, ou adicione `from __future__ import annotations` no topo dos arquivos afetados.

### `FileNotFoundError: ... palavras.txt`

O arquivo não está ao lado do `main.py`. Confira se `palavras.txt` está na **raiz do projeto**, e não dentro de `classes/` ou de outra pasta.

### `ValueError: O arquivo não contém palavras`

O `palavras.txt` existe, mas está vazio ou só tem linhas em branco. Adicione ao menos uma palavra.

### Acentos aparecendo errados (`heranÃ§a`)

O arquivo foi salvo em outra codificação. Salve `palavras.txt` como **UTF-8** (no VS Code: barra de status → *Encoding* → **Save with Encoding → UTF-8**).

### `TypeError: Can't instantiate abstract class ...`

Uma subclasse de `Embaralhador` ou `MecanicaDoJogo` não implementou todos os métodos marcados com `@abstractmethod`. A mensagem de erro lista quais estão faltando.

---

## 📐 UML

Diagrama de classes do projeto, com as interfaces, as classes, as fábricas e as relações entre elas (renderizado automaticamente pelo GitHub e pelo VS Code com a extensão *Markdown Preview Mermaid*).

```mermaid
classDiagram
    direction LR

    class Nivel {
        <<enumeration>>
        FACIL
        MEDIO
        DIFICIL
    }

    class Embaralhador {
        <<abstract>>
        +embaralhar(palavra) str
        +get_nivel() str
    }

    class EmbaralhadorInvertido
    class EmbaralhadorTrocaPares
    class EmbaralhadorAleatorio {
        +MAX_TENTATIVAS = 10
    }

    class MecanicaDoJogo {
        <<abstract>>
        #pontos
        #tentativas
        #numeros_tentativas
        #numero_fixo_de_palavras
        #numeros_palavras
        #jogo_terminado
        +fim_do_jogo() bool
        +pontuar()
        +incrementar_tentativas()
        +zerar_tentativas_por_palavras()
        +incrementar_numeros_palavras()
        +get_pontos() int
    }

    class MecanicaDoJogo3
    class MecanicaDoJogo5

    class BancoDePalavras {
        -_palavras: list~str~
        -_random: Random
        +sortear_palavra() str
        +get_quantidade() int
        +get_palavras() tuple
    }

    class FabricaEmbaralhadores {
        -_OPCOES
        +get_embaralhador() Embaralhador
    }

    class FabricaMecanicaDoJogo {
        -_OPCOES
        +get_mecanica() MecanicaDoJogo
    }

    class main {
        <<module>>
        +main()
        +nova_palavra()
    }

    Embaralhador <|-- EmbaralhadorInvertido
    Embaralhador <|-- EmbaralhadorTrocaPares
    Embaralhador <|-- EmbaralhadorAleatorio
    Embaralhador ..> Nivel

    MecanicaDoJogo <|-- MecanicaDoJogo3
    MecanicaDoJogo <|-- MecanicaDoJogo5

    FabricaEmbaralhadores ..> Embaralhador : cria
    FabricaMecanicaDoJogo ..> MecanicaDoJogo : cria

    main --> BancoDePalavras
    main --> FabricaEmbaralhadores
    main --> FabricaMecanicaDoJogo
    main ..> Embaralhador
    main ..> MecanicaDoJogo
```
