#include<stdio.h>

void add (int, int);
int add1(int, int);
int add2();
void add3();

int main(){
   int a, b, res;
   printf("enter the 2 values\n");
   //scanf("%d%d",&a,&b);

   //add(a,b);   //calling function

  // res = add1(a,b);
   //res = add2();
   //printf("result is %d",res);
   add3();

   
}



void add(int x, int y){      //function declaration
   int total = x + y;         //case 1
   printf("%d",total);        //function is not returning value so use void
}


int add1(int x,int y){     // case 2
   int total = x + y;      // function is returning int so use int 
   return total;
}


int add2(){               //case 3
   int x, y;              // function is not taking any arguement so blank ()
   scanf("%d%d",&x,&y);
   int total = x + y;
   return total;
}


void add3(){             //case 4
   int x,y;             //function not taking or returning arguement
   scanf("%d%d",&x,&y);
   int total = x + y;
   printf("%d",total);
}


