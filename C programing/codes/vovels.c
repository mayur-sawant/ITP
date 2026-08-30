#include<stdio.h>

int main(){
    printf("Enter the character to find vovel\n");

    char a;
    scanf("%c",&a);

    if(a=='a' || a=='e' || a=='o' || a=='i' || a=='u'){
        printf("The character %c is ovel",a);
    }

    else{
        printf("The character %c is not a ovel",a);
    }
}
