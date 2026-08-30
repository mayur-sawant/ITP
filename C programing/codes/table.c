#include<stdio.h>

int main(){
    printf("Enter the number to print the table\n");
    int num, table,a;
    scanf("%d",&num);
    
    

    for (a=1;a<=10;a++){
        table= num * a;
        printf("%d\n",table);
    }
}