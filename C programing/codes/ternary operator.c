#include <stdio.h>

int main(){
    int a,b, max;
    printf("Enter 2 digits\n");
    scanf("%d%d",&a,&b);

    (a>b)? printf("%d is greater number\n",a) : printf("%d is greater number\n",b);
    (a%2==0)? printf("%d is even mumber",a) : printf("%d is odd mumber",a);

    max = (a>b)? a : b;
    printf("\nThis the greater number %d",max);


}