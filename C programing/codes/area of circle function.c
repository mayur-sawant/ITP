#include<stdio.h>

float area(int);

int main(){

   int radius;
   printf("enter the radius of circle\n");
   scanf("%d",&radius);
   float res= area(radius);
   printf("area of cicle is %.2f",res);

}

float area(int x){
   float res = 3.14f * x * x;
   return res;
}
