#include<stdio.h>

int main(){
    int a;
    printf("Enter the marks");
    scanf("%d",&a);
    if (a>=85 && a<=100){
        printf("The grade is A");
    }
    else if(a>=75 && a<=84) {
        printf("The grade is B");
    }
    else if(a>=50 && a<=74){
        printf("The grade is C");
    }
    else {
        printf("Fail");
    }
}