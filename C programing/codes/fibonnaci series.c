#include<stdio.h>

int main(){
   int a=0;
   int b=1,c;
   for (int i=0;i<=10;i++){
      if (i<1){
         i=c;
         printf("%d\n",c);
      }
      else{
         c=a+b;
         a=b;
         b=c;
         printf("%d\n",c);
      }
   }

}