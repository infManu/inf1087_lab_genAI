# inf1087_lab_genAI
# lab - assistentes de IA

## informações de uso:
- IA: Chat GPT
- data de uso: 01/12/2026
- versão gratuita
- https://chatgpt.com/share/6b0ec3a1-1a58-83e9-9d13-37e19a14b378?ogimg=plain

## parte 2
1. pergunta: "Explique o que é criptografia na computação"
2. pergunta mais elaborada: "Estou estudando criptografia na computação para a minha aula no curso de Ciẽncia da Computação na universidade federal. Explique do que se trata o assunto, em um texto completo para que eu, estudante, consiga entender bem."
3. As respostas diferem bastante, principalmente na extensão e qualidade do conteúdo. A segunda resposta foi muito mais longa e completa, enquanto que a primeira foi breve e mais direta ao ponto para dar uma perspectiva geral, já que poderia ser para alguém que desconhece quaisquer termos da computação. Ao especificar o contexto e quem era o alvo da resposta, a IA dividiu em tópicos e detalhou conceitos teóricos e matemáticos, deu exemplos, diferenciou os tipos, mostrou as funções, incluiu o objetivo da criptografia, como ela é usada na internet, detalhou sobre sua conexão com ataques criptográficos e vulonerabilidades, e finalizou com uma visão acerca da criptografia no curso da Ciência da Computação. Foi uma resposta muito mais útil para um estudante do que a primeira.

## parte 3

- prompt: "Escreva um programa que leia um vetor de n inteiros e o inverta (o primeiro elemento passa a ser o último, e assim por diante), sem usar um segundo vetor — troque os elementos diretamente dentro do próprio vetor original."
código gerado:

```c
#include <stdio.h>

int main() {
    int n, i, aux;

    scanf("%d", &n);

    int vetor[n];

    // Leitura do vetor
    for (i = 0; i < n; i++) {
        scanf("%d", &vetor[i]);
    }

    // Inversão do vetor
    for (i = 0; i < n / 2; i++) {
        aux = vetor[i];
        vetor[i] = vetor[n - 1 - i];
        vetor[n - 1 - i] = aux;
    }

    // Impressão do vetor invertido
    for (i = 0; i < n; i++) {
        printf("%d ", vetor[i]);
    }

    printf("\n");

    return 0;
    }
```

- no código, cria-se 3 variáveis inteiras: n (tamanho do vetor), i (para usar nos for) e uma variável auxiliar. ele lê o vetor até n do usuário, sem nenhuma impressão na tela, depois inverte o vetor em mais um for, colocando o valor do vetor na posição i como auxiliar, para guardá-la, depois troca o valor da posição vetor[i] por vetor[n -1 - i], e depois desse ultimo coloca o valor que estava na auxiliar. depois, imprime tudo na tela.
 - achei um código simples, eu teria específicado o que está sendo lido, usando printf, e há alguns pontos desnecessários, como o último "\n". mas o código está bom para o exercício.

segundo prompt: "Escreva um programa que leia um vetor de n inteiros e o inverta (o primeiro elemento passa a ser o último, e assim por diante), sem usar um segundo vetor — troque os elementos diretamente dentro do próprio vetor original. Faça em python, pra um programador sênior, com comentários ao longo do código."

segundo código:

```python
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
``` 

- as duas respostas foram bem semelhantes, mas, na segunda, o código está muito mais fácil de entender. Foi fiel ao meu comando, e compreendi o código proposto pela IA. O primeiro eu já tinha feito como exercício, então entendi melhor, e consegui testá-lo no vscode com 3, 1, 2, 3 como entradas. No do python, consegui testá-lo no vscode também, com as mesmas entradas (3, 1 2 3), e a saída foi a mesma do código em C.

