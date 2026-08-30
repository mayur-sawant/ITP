create database itp;

use itp;

create table students1(
id int,
name varchar(50),
address varchar(50),
marks int);

insert into students (id, name, address, marks)
values (4,"mahesh","pune",98);

alter table students
rename column marks to total;

alter table students
add std varchar(5);

set SQL_SAFE_UPDATES = 0;

update students 
set std = 7 where id =3 ;

delete from students where std = 7;

select * from students;

alter table students 
drop column  std;

set SQL_SAFE_UPDATES=0;

update students
set course = "data science" where id = 3;