#include <stdio.h>

// Função para calcular o quadrado de um número
int quadrado(int n) {
    return n * n;
}

// Função para calcular o fatorial de um número
unsigned long long fatorial(int n) {
    if (n < 0) return 0; // Fatorial não definido para negativos
    unsigned long long fat = 1;
    for (int i = 2; i <= n; i++) {
        fat *= i;
    }
    return fat;
}

int main() {
    int opcao, numero;

    do {
        printf("\nMenu:\n");
        printf("1. Calcular o quadrado de um numero\n");
        printf("2. Calcular o fatorial de um numero\n");
        printf("3. Sair do programa\n");
        printf("Escolha uma opcao: ");
        scanf("%d", &opcao);

        switch (opcao) {
            case 1:
                printf("Digite um numero: ");
                scanf("%d", &numero);
                printf("O quadrado de %d -> %d\n", numero, quadrado(numero));
                break;
            case 2:
                printf("Digite um numero inteiro nao-negativo: ");
                scanf("%d", &numero);
                if (numero < 0) {
                    printf("Fatorial nao definido para numeros negativos.\n");
                } else {
                    printf("O fatorial de %d -> %llu\n", numero, fatorial(numero));
                }
                break;
            case 3:
                printf("Saindo do programa...\n");
                break;
            default:
                printf("Opcao invalida. Tente novamente.\n");
        }
    } while (opcao != 3);

    return 0;
}