create database CompanyDB;

use CompanyDB;

-- create Department table
create table Departments(
department_id int primary key,
dept_name varchar(50),
location varchar(50));


-- create Employees
create table Employees(
emp_id int primary key,
name varchar(50),
age int,
salary int,
department_id int,
manager_id int,
city varchar(50),
join_date date,

foreign key (department_id) references Departments(department_id),
foreign key (manager_id) references Employees(emp_id));


-- create project table
create table Projects(
project_id int primary key,
project_name varchar(50),
department_id int,
budget int,
foreign key(department_id) references Departments(department_id));



INSERT INTO Departments VALUES
(101,'HR','Pune'),
(102,'IT','Mumbai'),
(103,'Finance','Delhi');


INSERT INTO Employees VALUES
(1,'Amit',25,30000,101,NULL,'Pune','2022-01-10'),
(2,'Neha',28,40000,102,1,'Mumbai','2021-03-15'),
(3,'Raj',35,NULL,103,1,'Delhi','2020-07-20'),
(4,'Simran',30,45000,NULL,2,'Pune','2019-11-11'),
(5,'Karan',NULL,50000,101,2,NULL,'2018-05-05');

INSERT INTO Projects VALUES
(1,'Project A',101,100000),
(2,'Project B',102,NULL),
(3,'Project C',103,200000);