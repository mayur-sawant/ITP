#include <stdio.h>

int main(){
    int sub1, sub2, sub3, sub4, sub5, sum;
    float result;
    printf("Give 5 marks of subjects\n");
    printf("Enter the marks of sub 1\n");
    scanf("%d",&sub1);
    printf("Enter the marks of sub 2\n");
    scanf("%d",&sub2);
    printf("Enter the marks of sub 3\n");
    scanf("%d",&sub3);
    printf("Enter the marks of sub 4\n");
    scanf("%d",&sub4);
    printf("Enter the marks of sub 5\n");
    scanf("%d",&sub5);

    sum= sub1+sub2+sub3+sub4+sub5;

    result = sum/5;
    printf("your result is %f", result);
    printf(" percent");
    return 0;

}