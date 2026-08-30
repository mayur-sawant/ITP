/*when one by one character is stored in array is called as character array

chr [5]={'a','b','c','\0'};

here \0(null character)
\0 represents end of and array
\0 needs to be added by programmer explicitly
if size of the array is 5 then max  number we can store is 5-1
*/
/*
#include<stdio.h>

int main(){
   char a[7]={'a','b','c','d','\0','e','\0'};

   for (int i =0;i<=7;i++)
   printf("%c ",a[i]);
}*/

/*
string is group of character where all the characters will 
be stored in array at once
here \0 will be appended by compilor implicitly

char a[5]="pune";
*/

/*
#include<stdio.h>
int main(){
   char arr[5]="pune";
   printf("%s\n",&arr[0]);
   printf("%s\n",&arr[1]);
   printf("%s\n",&arr[2]);
   printf("%s\n",&arr[3]);

   char arr1[5]="punel"; //if the size of array is 5 then you have to leave one place empty for \0 or it will print garbage vLUE
   printf("%s\n",&arr1[0]);
   
   char arr3[15]="pune goa";
   printf("%s\n",arr3);
   printf("%c\n",arr3[0]+1);
   printf("%s\n",&arr3[3]);


}*/

/*how to take string input from user*/
#include<stdio.h>
int main(){
   /*
   char a[10];
   printf("Enter the string\n");
   scanf("%s\n",&a[0]);  //this will only accept one string e.g. hello world , so outout is hello only
   printf("%s\n",&a[0]);
   */

   char b[10];
   printf("Enter the string\n");
   gets(b);
   puts(b);


}


