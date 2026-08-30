#include<stdio.h>
#include<string.h>

//strlen()
/*this function is used for finding stringd length*/


//strcpy()
/*This function is used for copying one string in other string */


//strcat()
/*This ficntion is used to concatenate two strings */

//strrev()
/*This function is used to reverse the string */


//strcpm()
/*This funcntion is used to compare two strings baseed on the askii value of each character*/
/*if strign one is greater then string 2 then strcpm function will return 1
if bith the strings are equl it will return 0*/
/*
int main(){

   char str[10] = "pune";
   int length = strlen(str);
   printf("The length of the string is %d\n",length);

   char str2[10];
   strcpy(str2,str);
   printf("The copied string is %s\n",str2);

   //char str3[10];
   strcat(str2,str);
   printf("The concatianted string is %s\n",str2);

   strrev(str);
   printf("The reveresed string is %s\n",str);

   int s= strcmp(str,str2);
   printf("The comparison of string is %d\n",s);

}*/



/*accept strign from user and store it in reveresed format in other strign*/

/*
int main(){

   char str[5]="pune";
   char ttr[5];

   int x = strlen(str)-1;

   for (int i =0,b=3;i<=x;i++,b--){

      ttr[b]=str[i];
   }

   printf("%s",ttr);
}

*/




/*wp to accept string from a user and display weathrr the string is pallindrome or not*/
/*
int main(){
   char str[10];
   char str1[10];
   printf("Enter the string\n");
   scanf("%s",&str[0]);
   strcpy(str1,str);
   strrev(str1);
   int a= strcmp(str,str1);
   if (a==0){
      printf("String is pallindrome");
   }
   else{
      printf("String is not pallindrome");
   }

}*/


/*accept multi string from user and display 
1 no of words in that string
2 count the number of characters
3 count the vowels 
4 count scpace
5 count the occurance of a character given by user*/

int main(){
   char str[100];
   int words=0,cha=0,vowel=0,space=0, uscha=0;
   char a;
   printf("Enter the multistring \n");
   gets(str);
   printf("Enter the character to check its occurance\n");
   scanf("%c",&a);
   int len=strlen(str);

   for (int i=0; i<=len;i++){
      if (str[i]==a){
         uscha++;
      }
      if (str[i]==' '){
         space++;
      }
      if (str[i]=='a'|| str[i]=='e'|| str[i]=='o'|| str[i]=='i'|| str[i]=='u'){
         vowel++;
      }
      cha++;
   }

   words=space+1;

   printf("Total words are %d\n",words);
   printf("total characters are %d\n",cha);
   printf("total vowels are %d\n",vowel);
   printf("total occorance of user given ch are %d\n",uscha);
   printf("total space are %d\n",space);

}

