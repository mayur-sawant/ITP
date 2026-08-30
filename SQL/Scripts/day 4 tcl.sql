create database tcl ;

use tcl;

create table accounts (
acc_id int primary key,
name varchar (30),
balance int);

insert into accounts values (1, 'ram', 100000),
(2,'raj',500000),
(3, 'ajay',200000),
(4,'vijay', 1000),
(5,'jay',3000);

select * from accounts;


#perfomr a traansastion and permentaly save the changes after valies

start transaction;
update accounts 
set balance = balance + 2000
where acc_id = 4;
commit;


#perform a transaction of adding 5000 bonus to each employee

start transaction;

-------------------------------------------------------------------

set sql_safe_updates=0;

start transaction;
insert into accounts
values (6,"sania",20000);
commit;

-------------------------------------------------------------------

start transaction;
update accounts
set balance = balance + 2000;
commit; 

-------------------------------------------------------------------

start transaction;
delete from accounts
where acc_id = 5;
commit;

-------------------------------------------------------------------
# roll back =================

start transaction;
update accounts set
balance = balance + 2000
where acc_id = 4;
rollback;

start transaction;
insert into accounts 
values(12,"demo",1200);
rollback;

set sql_safe_updates = 0;
update accounts set
balance = balance + 5000
where acc_id in (1,2);

---------------------------------------------------------------------------------------------------

select * from accounts;

update accounts set
balance = balance - 500
where acc_id in (1,3,6);

update accounts set
balance = balance - 5000
where balance > 40000;
----------------------------------------------------------------------------------------------------

delete from accounts 
where name ="raj";

delete from accounts 
where acc_id = 2;

delete from accounts
where balance > 50000;

delete from accounts;                  #delete whole column as no where clause 

delete from accounts 
where acc_id in (1,2,3);

------------------------------------------------------------------------------------------------
