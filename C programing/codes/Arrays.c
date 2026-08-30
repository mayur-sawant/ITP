/*
Array
Array is a set of homogenious element stored in a contigenous memory location 
size of the array is fiexd that is we can not change thw size of an arrat at run time 
size of an array should be eihter integer constant or integer variable;
declaration of Array  :-
*/

#include<stdio.h>

int main(){
    int arr[5]={10,2,3,4,5};

    for (int i=0;i<=sizeof(arr)/sizeof(arr[0]);i++){
        printf("%d ",arr[i]);
    }
    printf("\n");
    arr[1]=20;

    for (int i=0;i<=sizeof(arr)/sizeof(arr[0]);i++){
        printf("%d ",arr[i]);
    }

    printf("\nsize of array is %d",sizeof(arr));

    printf("\n%d",(sizeof(arr[1])+(sizeof(arr[0]))));

    printf("\naddress of %d is %d",arr[1],&arr[1]);


}

/*
also if array is constant then its values can not be chaned 
*/

/*
memory representation of an array 


*/