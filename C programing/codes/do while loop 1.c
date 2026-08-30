#include<stdio.h>

int main(){
   int row, column,i,j;
   printf("enter row and column value\n");
   scanf("%d%d",&row,&column);

   for (i=1;i<=row;i++){
      //printf(" * ");

      for (j=1;j<=column;j++){
         printf(" * ");
      }
      printf("\n");
   }
  
   
}



