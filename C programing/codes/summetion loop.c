#include<stdio.h>

int main(){
    printf("summetion of number from 1 to 10\n");

    int a, sum=0;
    for (a=1;a<=10;a++){
        sum = sum + a;
        printf("%d\n",sum);

    }
}