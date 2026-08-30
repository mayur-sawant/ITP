#include <stdio.h>

int main(){
    printf("Enter the 3 digit number to find submession\n");
    int num;

    scanf("%d",&num);

    int x= num % 10;
    num= num/10;

    int y= num % 10;
    int z= num / 10;

    int sum = x + y + z;
    
    printf("The sum of number is %d", sum);


}