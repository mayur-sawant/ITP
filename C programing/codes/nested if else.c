#include<stdio.h>

int main (){
    printf("Enter the 3 digits\n");

    int a,b,c;
    scanf("%d%d%d",&a,&b,&c);

    if (a>c&&b>c){
        if (a>b){
            printf("%d is the greater number",a);
        }

        else{
            printf("%d is the greater number",b);
        }
    }
    else{
        printf("%d is the greater number",c);
    }
}