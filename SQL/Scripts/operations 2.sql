use dboperation;

--------------------------------------------------------------------------
# date opeartions

select department, year(join_date) as joinyear 
from employees
where department = 'IT';

select department, month(join_date) as joinmonth
from employees
where department = 'hr';

select city, year(join_date) as joinyear
from employees
where city = 'pune';

select city, month(join_date) as joinmonth
from employees
where city='mumbai';

select name, salary, day(join_date) as joinday
from employees
where salary > 40000;


















--------------------------------------------------------------------------------------
# number formatting ( used to foramte number data in sql)

#formate
select format(12345.123,2);

#round
select round(12345,-2);

#ceil
select ceil(12.3);

#floor
select floor(12.3);

#turncate
select truncate(12345.124,2);

#abs
select abs(-1999);

#mod
select mod(11,2);

#power
select power(2,3);

#sqrt
select sqrt(16);



--------------------------------------------------------------------------------------
# operators in sql

select * from employees
where department in ('it','hr');

select * from employees
where city not in ('pune','mumbai');

--------

select * from employees
where age between 30 and 50;

select * from employees
where salary not between 40000 and 50000;

--------

select * from employees
where name like 'a%';

select * from employees 
where name not like 'a%';

---------

select * from employees where salary < 50000;

select * from employees where salary <= 50000;

select * from employees where salary > 50000;

select * from employees where salary != 50000;

select * from employees where salary <> 50000;

select * from employees
where department ='it' and city = 'pune';

select * from employees
where department ='it' or city = 'pune';