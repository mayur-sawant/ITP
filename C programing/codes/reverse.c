#include <stdio.h>

int main(){
    printf("Enter the 3 digit number\n");
    int num;
    scanf("%d",&num);

    int x = num % 10;
    num = num / 10;

    int y = num % 10;
    int z = num / 10;
    int r=x y  z;

    printf("the reverse number is %d%d%d", x, y, z);
    
    if (num==)


}



#include <stdio.h>

int main() {
    int n, original, reversed = 0, remainder;

    printf("Enter an integer: ");
    scanf("%d", &n); // Read user input

    original = n; 

    // Reverse the number
    while (n != 0) {
        remainder = n % 10; // Extract the last digit
        reversed = reversed * 10 + remainder; // Build the reversed number
        n /= 10; // Remove the last digit
    }

    // Check if the original and reversed numbers are equal
    if (original == reversed) {
        printf("%d is a palindrome number.\\n", original);
    } else {
        printf("%d is not a palindrome number.\\n", original);
    }

    return 0;
}