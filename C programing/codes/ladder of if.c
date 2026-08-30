#include <stdio.h>

int main(){
    printf("Enter 3 digits\n");
    int a,b,c;
    scanf("%d%d%d",&a,&b,&c);

    if (a>b&&a>c){
        printf("This %d is the greater number",a);

    }

    if (b>a&&b>c){
        printf("This %d is the greater number",b);

    }

    else {
        printf("This %d is the greater number",c);

    }
}