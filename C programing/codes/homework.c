//accept num nd print its table

//calculate summesion from 1 to 10

//calculate multiplication from 1 to 10

//differecace btwn break and continue keyword(read only)

/*accept elements of an array from the user and display maximum element in that array
also display minimum number from the array itself */


#include<stdio.h>

int main(){
    int arr[5];
    int a;
    printf("Enter the 5 numbers\n");
    for (int i =0;i<=4;i++){
        scanf("%d",&a);
        arr[i]=a;
    }

    for (int i =0;i<=4;i++){
        printf("%d ",arr[i]);
    }

    int b=0;
    for (int i =0;i<=4;i++){
        if (arr[i]>b){
            b=arr[i];
        }
    }

    int c=b;
    for (int i =0;i<=4;i++){
        if (arr[i]<c){
            c=arr[i];
        }
    }

    printf("\nThe larger number in array is %d",b);
    printf("\nThe smallest number in array is %d",c);

}
