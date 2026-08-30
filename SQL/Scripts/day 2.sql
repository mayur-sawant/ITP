use itp;

create table employee (
id int,
name varchar(30),
salary decimal(5,2),
Join_date date,
contact_number char(10),
adress text,
login_time datetime);

insert into employee (id,name,salary,join_date,contact_number,adress,login_time)
values (1,"Suresh",250.23,'2001-01-01',"123456789","pune",'2001-01-01 11:11');

INSERT INTO employee VALUES
(1, 'Rahul Sharma', 450.50, '2022-03-15', '9876543210', 'Pune, Maharashtra', '2026-04-07 09:15:23'),
(2, 'Priya Singh', 520.75, '2021-07-20', '9123456780', 'Mumbai, Maharashtra', '2026-04-07 10:05:10'),
(3, 'Amit Verma', 380.00, '2023-01-10', '9988776655', 'Nagpur, Maharashtra', '2026-04-07 08:55:45'),
(4, 'Sneha Patil', 610.25, '2020-11-05', '9012345678', 'Kolhapur, Maharashtra', '2026-04-07 09:45:30'),
(5, 'Vikram Joshi', 470.90, '2022-06-18', '9090909090', 'Nashik, Maharashtra', '2026-04-07 11:20:15'),
(6, 'Anjali Mehta', 550.60, '2021-09-25', '9871234560', 'Delhi', '2026-04-07 10:50:05'),
(7, 'Rohan Deshmukh', 420.40, '2023-02-14', '9765432109', 'Pune, Maharashtra', '2026-04-07 09:10:55'),
(8, 'Neha Kapoor', 630.80, '2020-05-30', '9654321098', 'Bangalore', '2026-04-07 08:40:20'),
(9, 'Suresh Yadav', 390.10, '2022-12-12', '9543210987', 'Lucknow', '2026-04-07 11:05:35'),
(10, 'Kavita Nair', 580.00, '2021-03-08', '9432109876', 'Chennai', '2026-04-07 10:30:50');

set SQL_SAFE_UPDATES=0;

update employee
set id = 11 where name ="Suresh";



select * from employee order by id;

#--------------------------------------------------------------------------------------------------

#add new column employee email varchar 100
#rename the column employee_name
#modify salary column to allow large value
#delete the employee salary from id --
#change the table name to --
#display onlyv name and salary

alter table employee 
modify salary decimal(7,2);


update employee 
set salary = 25232.23 where id = 5;

alter table employee 
add column email varchar (30);

UPDATE employee SET email = 'rahul.sharma@gmail.com' WHERE id = 1;
UPDATE employee SET email = 'priya.singh@yahoo.com' WHERE id = 2;
UPDATE employee SET email = 'amit.verma@outlook.com' WHERE id = 3;
UPDATE employee SET email = 'sneha.patil@gmail.com' WHERE id = 4;
UPDATE employee SET email = 'vikram.joshi@yahoo.com' WHERE id = 5;
UPDATE employee SET email = 'anjali.mehta@outlook.com' WHERE id = 6;
UPDATE employee SET email = 'rohan.deshmukh@gmail.com' WHERE id = 7;
UPDATE employee SET email = 'neha.kapoor@yahoo.com' WHERE id = 8;
UPDATE employee SET email = 'suresh.yadav@outlook.com' WHERE id = 9;
UPDATE employee SET email = 'kavita.nair@gmail.com' WHERE id = 10;

desc employee; #to show the datatype of the table columns


alter table employee
rename column name to employee_name;

delete from employee
where id = 11;

alter table employee
rename to employee_details;

select * from employee_details order by id;

select employee_name, salary from employee_details order by id;

#---------------------------------------------------------------------------------------------------------

# where claus uses

select * from employee_details where salary >=25000 order by salary;

select employee_name from employee_details where adress ="bangalore";

update employee_details 
set salary = 25425.12 where id = 9;

select * from employee_details order by id;

