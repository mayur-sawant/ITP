#include<stdio.h>

int main(){
    printf("Enter the 3 digit number to find armstrong number or not\n");
    int num;
    scanf("%d",&num);
    int num1;

    int x = num % 10;
    num1 = num / 10;
    int y = num1 % 10;
    int z = num1 / 10;

    int x1 = x*x*x;
    int x2 = y*y*y;
    int x3 = z*z*z;

    int sum = x1 + x2 + x3;

    if (sum == num ) {
        printf("The number is armstrong number");
    }
    else {
        printf("The number is not armstrong number");
    }

    return 0;

}