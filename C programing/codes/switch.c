#include <stdio.h>

 int main(){

    printf("enter number from 1 to 3 \n");
    int a;

    scanf("%d",&a);
    switch (a){
        case 1: printf("you entered 1");
        break;
        case 2: printf("you entered 2");
        break;
        case 3: printf("you entered 3");
        break;

        default : printf("invalid option");
    }


 }