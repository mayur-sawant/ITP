use companydb;

alter table department 
add empid int;

alter table employees
add dep_id int;

alter table employees
add constraint fkd_dept 
foreign key (dep_id) references
department(dept_id);


alter table department 
add constraint fk_emp
foreign key (empid) references             # create constraint 
employees (empid);

----------------------------------------------------------------------

alter table department 
drop constraint fk_emp;               # delete constraint from table 
----------------------------
describe employees;                    # to check all the table info

select * from department ;

select * from employees;
----------------------------------------------------------------------------------------------

alter table employees
alter city set default "pune";           # to add default valur to column

-----------------------------------------------------------------------------------

alter table employees
add constraint chk_age                      # to set ccondition for column like age must be > 18
check (age >=18);

update employees
set age = 17 where id = 5;
----------------------------------------------------------------------------------

truncate table employees;                   # trucate

drop table employees;                       # drop 

------------------------------------------------------------------------------------

drop database company;
