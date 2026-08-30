create database february;

use february ;

CREATE TABLE february.students AS
SELECT * FROM itp.students;

CREATE TABLE students (
    id INT PRIMARY KEY,
    name VARCHAR(50),
    age INT,
    gender CHAR(10),
    address TEXT,
    total_marks DECIMAL(5,2),
    course VARCHAR(50)
);

alter table students
rename column total_marks to marks;

select * from students;

set SQL_SAFE_UPDATES=0;

update  students
set city = "Mumbai" where id=2;

INSERT INTO students VALUES
(1, 'Rahul Sharma', 20, 'Male', 'Pune, Maharashtra', 450.50, 'BCA'),
(2, 'Priya Singh', 21, 'Female', 'Mumbai, Maharashtra', 480.75, 'BBA'),
(3, 'Amit Verma', 19, 'Male', 'Nagpur, Maharashtra', 390.00, 'BSc'),
(4, 'Sneha Patil', 22, 'Female', 'Kolhapur, Maharashtra', 510.25, 'BCom'),
(5, 'Vikram Joshi', 20, 'Male', 'Nashik, Maharashtra', 420.90, 'BCA'),
(6, 'Anjali Mehta', 21, 'Female', 'Delhi', 495.60, 'BBA'),
(7, 'Rohan Deshmukh', 19, 'Male', 'Pune, Maharashtra', 405.40, 'BSc'),
(8, 'Neha Kapoor', 22, 'Female', 'Bangalore', 530.80, 'BCom'),
(9, 'Suresh Yadav', 20, 'Male', 'Lucknow', 370.10, 'BCA'),
(10, 'Kavita Nair', 21, 'Female', 'Chennai', 460.00, 'BBA');


select distinct course from students;

delete from students 
where id is NULL;

#-------------------------------------------------------------------------------------------------------------
#maths querries

select count(*) from students;

select max(marks) from students;

select min(marks) from students;

select sum(marks) from students;

select avg(marks) from students;

#--------------------------------------------------------------------------------------------------
# sorting queries 

select * from students order by marks;

select * from students order by marks desc;

#---------------------------------------------------------------------------------------------------
# 

select * from students limit 5;

select * from students limit 5 offset 2;

select * from students limit 1 offset 4;

#-----------------------------------------------------------------------------------------------------

select * from students 
where total_marks > 500;

select * from students 
where gender = "male";

select * from students 
where marks between 400 and 500;
#-----------------------------------------------------------------------------------------------------

select * from students 
where city in ("pune","bangalore");

select * from students
where city ='pune' or city ='bangalore';

select * from students
where name like "a%";

select * from students
where name like "%a%";

select * from students
where course like "%a";

select * from students
where course like "%c%";

select * from students
where course like "b%";

select * from students 
where marks>=400 
and city="pune";

# who has scored -- and bove and enrolled course --
select * from students
where marks >400 and course ="bca";

#--------------------------------------------------------------------------------------------
# not cluase used to filter and avoide the specific data

select * from students 
where not city = "pune";

select * from students
where not course = "bba";

select * from students
where not gender = "female";

select * from students
where gender <> "female";

select * from students 
where gender != "female";

#--------------------------------------------------------------------------------------------------

select * from students
where age > 19 and city = "bangalore";

select * from students 
where city = "pune" and marks > 400;