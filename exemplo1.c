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