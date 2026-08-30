//static variable can be declared globally as well as locall;
//initial value of static variable is 0
//storage is data section
//lifetime for local and global variable is through out the program
//scope of local static variable is within the block
//scope of global static variable is throuout the program

//hw difference btwn global and local variable 
// dtrn btwn global and local variable 
/*
the vairable declared within the paranthesis of any funciton is called as local varialbe
the variable declared woth staic keywpord is static variable

iniital value is garbage 
initial value is zero 

lifetime of local of variable is within the block, function
lifetime of static variable is throughout the program 

local 
int main(){
    show();
    show();                    this will reinitialize the value of varialbe everytime
    show();
    
    }

void show(){
    int x=0;
    printf("%d",x);
}

static
int main(){
    show();
    show();                    this will initialize the value of varialbe only once in profram 
    show();
    
    }

void show(){
    static int x=0;
    printf("%d",x);
}

local variable reinitialize itself 
static variable do not reinitiate itself

whenever the function is called a new memory is always created for local variable
whenever the fucntion is called the memory is only created once throughout the program

*/


/*
usage of static varialbe is ised tp count the number of time the funciton id callef form some other function

*/


#include<stdio.h>

int show();

int main (){
    
    show();
    show();
    int ctn= show();
    printf("%d times the fucntion was called\n",ctn);


}

int show(){
    static int x;
    printf("%d\n",x);
    x++;
    return x;

}
    