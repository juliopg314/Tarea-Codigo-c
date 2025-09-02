#include <stdio.h>

int main()
{
    char a, b;
    int suma;

    printf("Dame dos letras separadas por un espacio: ");
    scanf("%c %c", &a, &b);

    suma = a + b;

    printf("Valor de %c = %d \n", a, a);
    printf("Valor de %c = %d \n", b, b);
    printf("La suma de %c + %c es: %d", a, b, suma);

    return 0;
}
