def inverter_vetor(vetor: list[int]) -> None:
    """
    Inverte os elementos de uma lista de inteiros in-place.

    A lista original é modificada diretamente, sem a criação
    de uma segunda lista.

    Complexidade:
        Tempo: O(n)
        Espaço auxiliar: O(1)
    """
    # Inicializa os índices nas extremidades do vetor.
    esquerda = 0
    direita = len(vetor) - 1

    # Enquanto os índices não se encontrarem ou se cruzarem,
    # troca os elementos das posições correspondentes.
    while esquerda < direita:

        # Realiza a troca dos elementos sem perder seus valores.
        vetor[esquerda], vetor[direita] = (
            vetor[direita],
            vetor[esquerda]
        )

        # Avança o índice esquerdo e recua o direito,
        # aproximando ambos do centro do vetor.
        esquerda += 1
        direita -= 1


# Leitura da quantidade de elementos.
n = int(input())

# Leitura dos n inteiros em uma única linha.
vetor = list(map(int, input().split()))

# Validação da quantidade de elementos informada.
if len(vetor) != n:
    raise ValueError("A quantidade de elementos deve ser igual a n.")

# Inverte o vetor original.
inverter_vetor(vetor)

# Exibe o vetor invertido.
print(*vetor)