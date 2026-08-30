#include<stdio.h>

int main(){
    int counter =0;
    int num = 1;
    while(counter<25){
        int rem;
        int temp = num; 
        int total = 0;
        int digits = 0;
         while(temp != 0){
            digits++;
            temp /= 10;
        }
        temp = num;

        while(temp!=0){
            rem = temp % 10;
            temp = temp / 10;
            int power = 1;
            for (int i=0;i<digits;i++){
                power *= rem;
            }
            total += power;
        }

        if (total == num){ 
            printf("%d\n",num);
            counter++;
        }
        num++;

    }

    printf("total %d number\n",counter);
   

    

}