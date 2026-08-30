create database company;
use company;

create table  employees(
empid int primary key,
name varchar(20),
age int,
salary int,
department varchar(20));

create table department(
dept_id int primary key,
dept_name varchar(20));

select * from employees;

alter table employees
modify salary float;






