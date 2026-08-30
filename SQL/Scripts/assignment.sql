use itp;

show tables;

select * from students;

select * from students1;

alter table students1 
add foregn int;

start transaction;

alter table students1
drop constraint newk1;

alter table students1
add constraint newk3
foreign key (id) references
 students(id);



