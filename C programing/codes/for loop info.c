#include<stdio.h>

int main(){
    int a;
    for (a=1;a<=10;a++){
        printf("%d\n",a);
    }
    printf("%d\n",a);//prints 11 as a++ false and breaks loop


    
    for (a=10;a>=1;a--){
        printf("%d\n",a);
    }
 
    printf("%d\n",a);
}