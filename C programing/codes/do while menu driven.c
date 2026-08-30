#include<stdio.h>

int main(){
    int a,b,res,c;
    printf("Enter two numbers\n");
    scanf("%d%d",&a,&b);

    do {
        printf("The menu is\n");
        printf("1. Add\n2. Subtract\n3. divide\n4. exit\n");
        printf("----------\n");
        printf("Enter the choice\n");
        scanf("%d",&c);
        switch (c)
        {
        case 1:
            res = a+b;
            printf("The addition is %d\n",res);
            
            break;

        case 2:
            res = a-b;
            printf("The subtraction is %d\n",res);
            break;
            
        case 3:
            res = a/b;
            printf("The Division is %d\n",res);
            break;


        default:
            printf("Enter the valid input \n");
            break;
        }
        printf("----------\n");
    }

    while(c!=4);{
        printf("Bye...");
    }
}