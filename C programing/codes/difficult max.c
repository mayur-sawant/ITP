#include<stdio.h>

int main(){
    int num,a= 10,b= 2;
    num = 5;
    b = (num == 5)? a++ : b++;
    printf("%d %d %d",a,b,num); 
}