#include<stdio.h>

int main(){
    int arr[5]={2,54,1,5,6};
    int temp,size=5;

    for (int i =0; i<size-1;i++){
        int min = i;
        for (int j=i+1;j<size;j++){
            if (arr[j]<arr[min]){
                min =j;
            }
        }

        temp= arr[i];
        arr[i]=arr[min];
        arr[min]=temp;
    }

    for (int i =0;i<size;i++){
        printf("%d ",arr[i]);
    }
}