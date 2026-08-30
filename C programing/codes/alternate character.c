#include<stdio.h>
int main(){
    char a= 'A';
    int b = a;
    for (;b<=90;b++){
        if (b%2==0)
        printf("%c\n",b);
    }
}