#include <stdio.h>

int main(){
    printf("Enter the 2 number\n");
    int a, b;
    scanf("%d%d",&a, &b);

    if (a>b){
        printf("%d is greater",a);
    }
    else {
        printf("%d is greater",b);
    }
    return 0;
} 