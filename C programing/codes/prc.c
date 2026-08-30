#include <stdio.h>

int main() {
    int a;
    scanf("%d", &a);

    int total = 0, rem;
    int temp = a;

    while (a != 0) {
        rem = a % 10;
        total = total + (rem * rem * rem);
        a = a / 10;
    }

    if (total == temp)
        printf("Armstrong number");
    else
        printf("Not Armstrong");

    return 0;
}