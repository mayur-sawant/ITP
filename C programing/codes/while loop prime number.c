#include<stdio.h>

int main(){
   int sum=1,num, rem ,x =2;
   printf("Enter the number\n");
   scanf("%d",&num);

   while(x<num){
      rem = x%10;
      if (rem==0){
         sum = 0;
         break;
      }
      x++;
   }

   if (sum == 1){
      printf("the number is prime number");
   }

   else{
      printf("the number is not prime number");
   }
}



