#include<stdio.h>

int main(){
    int arr[10]={5,9,17,23,25,45,59,63,71,89};
    int size=10, low=0, high=size-1, mid;
    int value=59;
    int flag = 0;

    while(low <= high){
        mid = (low + high) / 2;

        if (arr[mid] == value){
            printf("Found at index %d", mid);
            flag = 1;
            break;
        }
        else if(arr[mid] < value){
            low = mid + 1;
        }
        else{
            high = mid - 1;
        }
    }

    if(flag == 0){
        printf("Not found");
    }

    return 0;
}