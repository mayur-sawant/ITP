#include<stdio.h>

void fact (int);
int fact1(int);
int fact2();
void fact3();

int main(){
   int num;
   
   printf("enter the number\n");
   //scanf("%d",&num);
   //fact(num);

   //int res = fact1(num);

   //int res = fact2();
   //printf("%d\n",res);

   fact3();



   
}


void fact (int x){
   int i,factor = 1;
   for(i=1;i<=x;i++){
      factor = factor * i;

   }
   printf("%d",factor);

}


int fact1 (int x){
   int i, factor =1;
   for (i=1;i<=x;i++){
      factor = factor * i;
   } 

   return factor;

}


int fact2(){
   int i, num, factor=1;
   scanf("%d",&num);
   for (i=1;i<=num;i++){
      factor = factor * i;
   }

   return factor;
}


void fact3(){
   int i, num, factor=1;
   scanf("%d",&num);
   for (i=1;i<=num;i++){
      factor = factor * i;
   }

   printf("%d",factor);
}





