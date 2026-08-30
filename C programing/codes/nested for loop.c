#include<stdio.h>

int main(){
   int row, column,i,j;/*
   printf("enter row and column value\n");
   scanf("%d%d",&row,&column);

   for (i=1;i<=row;i++){
      //printf(" * ");

      for (j=1;j<=column;j++){
         printf(" * ");
      }
      printf("\n");
   }*/

   
   int sum = 0;
   row = 5;
   column = 15;
   int a = 1;

/*
   for (i=1;i<=row;i++){
      //printf(" * ");

      for (j=1;j<=i;j++){
         printf(" %d ",a);
         a+=1;

         //printf(" %d ",i);
      }
      printf("\n");
   }*/

   /*
   char r = 'A';
   int y = r;

   for (i=1;i<=row;i++){
      //printf(" * ");

      for (j=1;j<=i;j++){


         printf(" %c ",r);


         //printf(" %d ",i);
      }
      r++;
      printf("\n");
   }*/

/*
    i =5;

   for (;i>=1;i--){
      
       //  printf(" * ");
         for (j=1;j<=i;j++){
            printf(" * ");
         }
      printf("\n");
      
   }*/

/*
    char t = 'O';
    i =5 ;

   for (;i>=1;i--){
      
       //  printf(" * ");
         for (j=1;j<=i;j++){
            printf(" %c ",t--);
         }
      printf("\n");
      //t--;
*/

     /* char t = 'A';
    i =5 ;

   for (;i>=1;i--){
      
       //  printf(" * ");
         for (j=1;j<=i;j++){
            printf(" %c ",t);
         }
      printf("\n");
      t++;
      
   }*/


   
    i =5 ;

   for (;i>=1;i--){
      
       //  printf(" * ");
         for (j=1;j<=i;j++){
            printf(" %d ",j%2);
         }
      printf("\n");
      //t--;
   }


   






  
   
}



