#include<stdio.h>

int main(){
    printf("Enter the input to find if its digit or character\n");
    char a;
    scanf("%c",&a);

    int b;
    b = a;

    if (b >=48&& b<=57 ){
        printf("The input is digit and ascii value is %d", b);
    }
    else {
        printf("The input is character and ascii value is %d", b);
    }
}