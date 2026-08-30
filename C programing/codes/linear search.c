#include <stdio.h>

int main() {
   int arr[5] = {63,4,5,3,12}, i, j, temp,search=31;
   int size = 5;

   for (int i =0; i <size;i++){
       if(arr[i]==search){
           printf("found at %d",i);
       }
   }
   
   if(i==size){
       printf("not found");
   }
}