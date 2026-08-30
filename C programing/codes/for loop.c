#include<stdio.h>
int main(){
    int a,b;
    for (a=1; a<=5;a++){
        printf("%d\n",a);
    }

    for (b=5; b>=1;b--){
        printf("%d\n",b);
        if(b<=2){
            break;
        }
        
    }

}