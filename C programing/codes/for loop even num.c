//even number btn 2 to 20

#include<stdio.h>
int main(){
    int a;
    for (a=1;a<=20;a++){
        if (a%2==0){
            printf("%d\n",a);
        }
    }

    for (a=2;a<=20;a=a+2){
        printf("%d\n",a);
        
    }
}