#include<stdio.h>

int main(){
   int sum,num1, rem , total =0;
   printf("Enter the number\n");
   scanf("%d",&sum);
   num1 = sum;

   while(sum!=0){
      rem = sum % 10;
      sum = sum / 10;
      total = total + rem * rem * rem ;

   }

   if (num1==total){
      printf("The number is armstrong number\n");
   }

   else{
      printf("The number is not armstrong number\n");
   }
}



