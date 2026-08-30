#include <stdio.h>

int main(){
    printf("Enter the value of a and b\n");
    int a,b, result=0;
    scanf("%d%d",&a,&b);
    printf("Choose one option \n 1.add\n 2.sub\n 3.divide\n");
    int op;
    scanf("%d",&op);
    switch(op){
        case 1 : result = a+b;
        break;

        case 2: result = a-b;
        break;

        case 3: result = a/b;
        break;

        default : printf("invalid input\n");
    }
    printf("The result is %d\n",result);
}