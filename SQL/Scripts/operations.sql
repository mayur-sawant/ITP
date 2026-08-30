create database dboperation;

use dboperation;

create table employees (
emp_id int primary key,
name varchar (50),
age int,
salary int,
department varchar(30),
city varchar (30),
join_date date);

select * from employees;

INSERT INTO employees VALUES
(11,'ex',23,15000,'re','pune','2022-10-10')
(1, 'Amit', 25, 30000, 'HR', 'Pune', '2022-01-10'),
(2, 'Neha', 28, 40000, 'IT', 'Mumbai', '2021-03-15'),
(3, 'Raj', 35, 50000, 'Finance', 'Delhi', '2020-07-20'),
(4, 'Simran', 30, 45000, 'IT', 'Pune', '2019-11-09'),
(5, 'John', 40, 60000, 'HR', 'Chennai', '2018-05-05'),
(6, 'Sara', 27, 38000, 'Finance', 'Mumbai', '2022-09-09'),
(7, 'Tom', 32, 52000, 'IT', 'Delhi', '2021-06-18'),
(8, 'Riya', 26, 31000, 'HR', 'Pune', '2023-08-14'),
(9, 'Karan', 29, 42000, 'Finance', 'Chennai', '2020-12-25'),
(10, 'Meena', 31, 47000, 'IT', 'Mumbai', '2019-08-30');

-----------------------------------------------------------------------------------------------


select * from employees
order by age desc limit 5;

select department from employees limit 5;

select city from employees limit 5;

select salary from employees limit 5;

select age from employees limit 3;

select * from employees 
where department = 'IT'
limit 5;

select * from employees 
where city = 'pune'
limit 5;

select * from employees
order by join_date
limit 5;

select * from employees
order by join_date
desc limit 5;

select * from employees
where salary > 40000
limit 5;

select * from employees 
order by salary < 40000
limit 5;

select * from employees
where department = 'finance'
limit 5;

select * from employees
where city = 'mumbai'
limit 5;

select * from employees
order by age
limit 3;

select * from employees 
order by age 
desc limit 3;

select min(age) from employees;

select * from employees
order by age
limit 1;

select max(age) from employees;

select * from employees
order by age
desc limit 1;

select * from employees 
limit 3 offset 2;

select * from employees
where age > 30
limit 2 offset 3;

select * from employees 
limit 1 offset 3;

select * from employees
order by salary desc 
limit 5 offset 3;
 
 -- second highest salary epmloyee using limit & offset
 
 select * from employees
 order by salary
 limit 1 offset 1;
 
 -- retrieve third lowest age employee
 select * from employees
 order by age
 desc limit 1 offset 2;
 
 -- display employees ranked 3rd to 6th based on salary
 select * from employees
 order by salary 
 limit 3 offset 2;
 
 -- get middle 3 records from employee table
 
 select * from employees
 order by emp_id
 limit 3 offset 3;
 
 
 -- retrieve last 5 records from employees table using llimit 
 
 select * from employees
 order by emp_id
 desc limit 5;
 
select * from employees
order by department, salary desc;      # this sorts by doing small group
                                        # like doing small departmeny group and sub order by salary in decending
  
select * from employees 
order by city desc, name;


-- display all empoyees sorted by joining date old to new

select * from employees 
order by join_date
desc;

-- dislpay all employees sorted by joinig date in descending order new first

select * from employees
order by joing_date;

select * from employees
order by department, salary;

select * from employees
order by department desc, salary desc;

select * from employees
order by city, name;

select * from employees
order by city desc, name;

select * from employees
order by age, salary;

select * from employees
order by age desc, salary;

select * from employees
order by salary, city;

select * from employees
order by salary desc, city;

select * from employees
order by name, age;
------------------------------------------------------------------------------------------------------
# group by clause

select department, count(*)
from employees
group by department;

select department, avg(salary)
from employees
group by department;

select department, min(salary)
from employees
group by department;

select department, sum(salary)
from employees
group by department;

select city, avg(salary)
from employees
group by city;

select city, min(salary)
from employees
group by city;

select city, max(salary)
from employees
group by city;

select city, name
from employees                  #practise
group by city,name;

select city, max(age)
from employees
group by city;

select department, count(emp_id)
from employees
group by department;

select department,city, count(*)
from employees
group by department,city;

select department,city, sum(salary)
from employees where department = 'hr'and city='pune'
group by department,city;

select department,city, sum(salary)
from employees
group by department,city;

---------------------------------------------------------------------------------------

select salary,department, city, count(emp_id), avg(salary), max(salary), min(salary) 
from employees
group by city, department;

-----------------------------------------------------------------------------------------------
# having clause

select city, avg(salary)
from employees
group by city
having avg(salary) > 40000;

select department, avg(salary)
from employees
group by department 
having avg(salary)>45000;


select department, sum(salary)
from employees
group by department 
having sum(salary) > 45000;

select city, sum(salary)
from employees
group by city 
having sum(salary) > 40000;


select department, max(salary)
from employees
group by department 
having max(salary) > 50000;

select city, max(salary)
from employees
group by city 
having max(salary) > 50000;

select department, min(salary)
from employees
group by department 
having min(salary) < 35000;

select city, min(salary)
from employees
group by city 
having min(salary) < 35000;

select city, max(age)
from employees
group by city
having max(age) > 35;

select city, min(age)
from employees
group by city
having min(age) > 20;


-------------------------------------------------------------------------------------------------------------
# as,alias clause                             for naming the outout column its for output only no save

select count(*) as countemp from employees;

select sum(salary) as totalsal from employees;

select min(salary) as totalsal from employees;

select max(salary) as totalsal from employees;

select count(distinct city) as totalcity from employees;

select count(distinct department) as totaldept from employees;

select count(distinct age) as totalage from employees;

select min(age) as minage from employees;

select max(age) as maxage from employees;

select sum(age) as sumage from employees;

select avg(age) as avgage from employees;

select count(*) as countemp
from employees
where city = 'pune';

select count(*) as maxsal
from employees
where salary > 40000;

select max(salary) as maxsal
from employees
where salary > 40000;

---------------------------------------------------------------------------------------------------------
#practice 

SELECT COUNT(*) FROM employees 
WHERE department = 'IT';

SELECT SUM(salary) FROM employees 
WHERE city = 'Pune';

SELECT AVG(salary) FROM employees 
WHERE department = 'HR';

SELECT MAX(salary) FROM employees 
WHERE city = 'Mumbai';

SELECT MIN(salary) FROM employees 
WHERE department = 'Finance';

SELECT COUNT(*) FROM employees 
WHERE salary > 40000;

SELECT SUM(salary) FROM employees 
WHERE age > 30;

SELECT AVG(age) FROM employees 
WHERE salary > 35000;

SELECT MAX(age) FROM employees 
WHERE city = 'Delhi';

SELECT MIN(age) FROM employees 
WHERE city = 'Chennai';

SELECT COUNT(*) FROM employees 
WHERE department = 'HR';

SELECT SUM(age) FROM employees 
WHERE department = 'IT';

SELECT avg(age) from employees
where city = 'pune';

select min(salary) from employees
where city = 'mumbai';

-----------------------------------------------------------------------------------------------------------------
#upper, lower, length

select upper(city) from employees;

select lower(city) from employees;

select city, length(city) from employees;

------------------------------------------------------------------------------------------------------------------
#concate 
select concat(name, city)
from employees;

select concat(name, ' works in ',city)
from employees;

select concat(name, '  ',city)
from employees;

select concat(name, ' works in ',city) as details
from employees;

----------------------------------------------------------------------------------------------------------------------
# sustr                         to trim the output to specific character length 

select city,substr(city,1,4) 
from employees;

select name, substr(name,1,3)
from employees;

select department, substr(department,2,4)
from employees;

select department, upper(substr(department,2,4))
from employees;

-----------------------------------------------------------------------------------------------------------------
#replace

select city, replace(city,'i','@')
from employees;

select department ,replace(department, 'a','*') as details      # this will do permanent change in table means exchange a -> @
from employees;

select * from employees;

update employees
set department= replace(department, 'r','@')
where emp_id = 11;


----------------------------------------------------------------------------------------------------------
# trim                    delete white spaces from both left and right

select trim('  hello  ') as result;

# rtrim               deletes right side space
select rtrim('  hello  ') as result;

#ltrim                  deletes left side space
select ltrim('  hello  ') as result;

-----------------------------------------------------------------------------------------------------------
# locate      search the character adn return index of it

select name, locate('i',name) 
from employees;

select name, locate('am',name) 
from employees;

#instr    same as locate you can use any one of rhis to locate the data

select name, instr(name, 'i')
from employees;

select name, instr(name, 'am')
from employees;

-------------------------------------------------------------------------------------------------------
#char_length gives length of character same as length function

select department, char_length(department) 
from employees;

#character_length       same as char_lenght

select department, character_length(department)
from employees;

--------------------------------------------------------------------------------------------------------------

select name from employees 
where char_length(name) = 
(select max(char_length(name)) 
from employees);

