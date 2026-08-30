/*wrp to accept element of an array an display its contents*/

#include<stdio.h>
/*
int main(){
   int arr[5];
   int a=0;
   float avg;
   printf("enter the 5 value of array\n");
   for (int i=0;i<=5;i++){
      scanf("%d",&arr[i]);

   }

   for (int i =0;i<=sizeof(arr)/sizeof(arr[0]);i++){
      printf("%d ",arr[i]);
   }

   for (int i =0;i<=sizeof(arr)/sizeof(arr[0]);i++){
      a = a + arr[i];
   }

   printf("\nsummetion of array is %d",a);
   avg = (float)a/(sizeof(arr)/sizeof(arr[0]));
   printf("avg %d",avg);
}

*/

/*accept elements of the array from the user and copy that element into second element*/

/*
int main(){
   int arr[5]={1,2,3,4,5};
   int arr1[5];
   int a=0;

   for (int i =0;i<=4;i++){
      arr1[i]=arr[i];
   }

   for(int i=0;i<=4;i++){
      if (arr[i]>a){
         a=arr[i];
      }
   }
   int b=0;
   printf("\n%d",a);

   for(int i=0;i<=4;i++){
      if (arr[i]>b&&arr[i]<a){
         b=arr[i];
      }
   }
   printf("\n%d",b);
   
}*/

/*accept elements of an array from the user and display maximum element in that array
also display minimum number from the array itself */

/*accept elements of array and store even number in second nunber*/
/*
int main(){

   int arr[5],arr1[5]={0},a=0,b=0;
   printf("Enter the 5 numbers for array\n");

   for (int i =0; i <=4;i++){
      scanf("%d",&arr[i]);
   }

   for (int i=0;i<=4;i++){
      if (arr[i]%2==0){
         arr1[b]=arr[i];
         b++;
      }
   }

   for(int i=0;i<b;i++){
      printf("%d ",arr1[i]);
   }

}*/

/*1+2=1 ,2+3=2 same like fibonnaci series etc*/
/*
int main(){
   int arr[5],arr1[5]={0},a=1,total=0;
   printf("Enter 5 numbers for array\n");

   for (int i =0;i<=4;i++){
      scanf("%d",&arr[i]);
   }

   for (int i=0;i<4;i++){
      arr1[i] = arr[i]+arr[a];
      a++;

   }

   for(int i=0;i<4;i++){
      printf("%d ",arr1[i]);
   }
}*/


/* display size of the lenght of the array*/
/*
int main (){
   int arr[50],a,b;

  int length = sizeof(arr)/sizeof(arr[0]);
  printf("%d",length);
}



*/
/*

int main(){
   int arr[]={1,2,3,4,5};

   int size=sizeof(arr);
   int len = size/sizeof(arr[0]);
   printf("lenght of arrat is %d",len);
}*/

/*accept array elemenst from the user ane reverse the element and sored revered elemne in second array*/

int main(){
   int arr[5]={1,2,3,4,5};
   int arr1[5], a=4;


   for (int i =0;i<=4;i++){
      arr1[a]=arr[i];
      a--;
   }

   for (int i =0;i<=4;i++){
      printf("%d ",arr1[i]);
   }
}