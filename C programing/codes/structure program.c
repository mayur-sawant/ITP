#include<stdio.h>

struct student{
    int age;
    char name[10];
};



int main(){
    struct student a={21,"hello"};

    struct student* b=&a;

    printf("%d %s\n",a.age,a.name);
    printf("%d %s",b->age,b->name);
}