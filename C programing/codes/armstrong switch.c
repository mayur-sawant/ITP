#include<stdio.h>

int main(){
    int num,b,i,c=1;
    int l,num12,m,n;

    printf("Enter the three digit value\n");
    scanf("%d",&num);
    printf("1.Armstrong number\n2.Prime number\n3.Reverse number\n");
    scanf("%d",&b);

    switch (b)
    {

    default:
        printf("Invalid input");
        break;

        
    case 1:
        int num1;

        int x = num % 10;
        num1 = num / 10;
        int y = num1 % 10;
        int z = num1 / 10;

        int x1 = x*x*x;
        int x2 = y*y*y;
        int x3 = z*z*z;

        int sum = x1 + x2 + x3;

        if (sum == num ) {
            printf("The number is armstrong number");
        }
        else {
            printf("The number is not armstrong number");
        }

    break;

    case 2:
        if (num <=1){
            printf("The number is not Prime number");
        }
        else {
            for (i=2;i*i<=num;i++){
                if ((num - (num / i) * i) == 0){
                    c=0;
                    break;
                }
                
            }
            if(c==1){
                printf("The number is Prime number");
            }
            else{
                printf("The number is not Prime number");
            }
        }
        
    break;

    case 3:
    
        int l = num % 10;
        num12 = num / 10;
        int m = num12 % 10;
        int n = num12 / 10;

        
        printf("%d%d%d",l,m,n);
    break;
    
    
    }

    

}