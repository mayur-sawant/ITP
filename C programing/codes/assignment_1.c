#include<stdio.h>

int main(){
    int counter =0;
    int i =1;
    while(i<=999){
        int rem;
        int temp = i; 
        int total = 0;
        int digits = 0;
         while(temp != 0){
            digits++;
            temp /= 10;
        }
        temp = i;

        while(temp!=0){
            rem = temp % 10;
            temp = temp / 10;
            int power = 1;
            for (int i=0;i<digits;i++){
                power *= rem;
            }
            total += power;
        }

        if (total == i){ 
            printf("%d\n",i);
            counter++;
        }
       
        i++;

    }

    printf("total %d number under 999\n",counter);
   

    

}