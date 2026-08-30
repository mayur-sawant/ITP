#include<stdio.h>

int main(){
    float radius;
    const float pie = 3.14;
    float A;
    printf("enter the radius of circle");
    scanf("%f",&radius);
     A = pie *  radius * radius;
    printf("area of circle %f", A);

}