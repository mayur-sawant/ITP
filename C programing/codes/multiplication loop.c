#include<stdio.h>

int main(){
    printf("multiplication from 1 to 10\n");

    int a, mul=1;
    for (a=1;a<=10;a++){
        mul=mul * a;
        printf("%d\n",mul);
    }
}