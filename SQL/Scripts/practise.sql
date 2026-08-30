create database practice;
use practice;


CREATE TABLE orders (
    order_id INT PRIMARY KEY,
    customer_name VARCHAR(50),
    product VARCHAR(50),
    quantity INT,
    price DECIMAL(6,2),
    order_date DATE,
    city VARCHAR(50)
);

INSERT INTO orders VALUES
(101, 'Rahul', 'Laptop', 1, 5000.00, '2026-03-01', 'Pune'),
(102, 'Priya', 'Mobile', 2, 5000.50, '2026-03-02', 'Mumbai'),
(103, 'Amit', 'Headphones', 3, 1200.75, '2026-03-03', 'Nagpur'),
(104, 'Sneha', 'Tablet', 1, 2000.00, '2026-03-04', 'Delhi'),
(105, 'Vikram', 'Keyboard', 2, 800.25, '2026-03-05', 'Nashik'),
(106, 'Anjali', 'Mouse', 4, 500.00, '2026-03-06', 'Bangalore'),
(107, 'Rohan', 'Monitor', 1, 2000.00, '2026-03-07', 'Pune'),
(108, 'Neha', 'Printer', 1, 8500.90, '2026-03-08', 'Chennai'),
(109, 'Suresh', 'Camera', 1, 3000.00, '2026-03-09', 'Lucknow'),
(110, 'Kavita', 'Speaker', 2, 2500.60, '2026-03-10', 'Mumbai');


select * from orders;

select product, quantity from orders
where quantity > 1;

select * from employees;

select max(age) from employees;

select * from employees
order by emp_id 
limit 4 offset 2;

select * from employees
order by salary desc, age;

select * from employees
order by department, salary desc;

select * from employees 
order by join_date;

select * from employees 
order by join_date desc;

select * from employees
order by name,salary desc;

-- Show all organizers with their event names.
select o.name, e.event_name
from events e
right join organizers o
on e.organizer_id = o.organizer_id;

-- Display organizer name and event name (include organizers without events).
select o.name, e.event_name
from events e
right join organizers o
on e.organizer_id = o.organizer_id;

-- Show organizers who do not have any events.
select o.name
from events e
right join organizers o
on e.organizer_id = o.organizer_id
where e.event_id is null;

-- Display organizer name and event budget.
select o.name, e.budget
from events e
right join organizers o
on e.organizer_id = o.organizer_id;

-- Show all organizers and event dates.
select o.name, e.event_date
from events e
right join organizers o
on e.organizer_id = o.organizer_id;

-- Display organizers where event is NULL.
select o.name
from events e
right join organizers o
on e.organizer_id = o.organizer_id
where e.event_id is null;

-- Show organizer name and event name where event date is NULL.
select o.name, e.event_name
from events e
right join organizers o
on e.organizer_id = o.organizer_id
where e.event_date is null;

-- Display organizers with events having budget > 30000.
select o.name, e.event_name
from events e
right join organizers o
on e.organizer_id = o.organizer_id
where e.budget > 30000;

-- Show all organizers sorted by name with event details.
select o.name, e.event_name
from events e
right join organizers o
on e.organizer_id = o.organizer_id
order by o.name;

-- Display organizer name and event name where budget is NULL.
select o.name, e.event_name
from events e
right join organizers o
on e.organizer_id = o.organizer_id
where e.budget is null;

-- Show organizers from Pune with their events.
select o.name, e.event_name
from events e
right join organizers o
on e.organizer_id = o.organizer_id
where o.city = 'pune';

-- Display all organizers even if event_id is NULL.
select *
from events e
right join organizers o
on e.organizer_id = o.organizer_id;

-- Show organizer name and event name where organizer city is NULL.
select o.name, e.event_name
from events e
right join organizers o
on e.organizer_id = o.organizer_id
where o.city is null;

-- Display organizers who have no matching events.
select o.name
from events e
right join organizers o
on e.organizer_id = o.organizer_id
where e.event_id is null;

-- Show all organizers and events ordered by event date.
select o.name, e.event_name, e.event_date
from events e
right join organizers o
on e.organizer_id = o.organizer_id
order by e.event_date;

-- Display organizer email and event name.
select o.contact_email, e.event_name
from events e
right join organizers o
on e.organizer_id = o.organizer_id;

-- Show organizers where event budget is greater than 40000.
select o.name, e.event_name
from events e
right join organizers o
on e.organizer_id = o.organizer_id
where e.budget > 40000;

-- Display organizer name and event name where event is missing.
select o.name, e.event_name
from events e
right join organizers o
on e.organizer_id = o.organizer_id
where e.event_id is null;

-- Show all organizers and replace NULL event names with 'No Event'.
select o.name, ifnull(e.event_name, 'no event') as event_name
from events e
right join organizers o
on e.organizer_id = o.organizer_id;

-- Display organizers whose contact_email is NULL with event details.
select o.name, e.event_name
from events e
right join organizers o
on e.organizer_id = o.organizer_id
where o.contact_email is null;

-- ====================================================================================================================================================
#full join

-- Show all events and organizers (matched and unmatched).
select e.event_name, o.name
from events e
left join organizers o
on e.organizer_id = o.organizer_id

union

select e.event_name, o.name
from events e
right join organizers o
on e.organizer_id = o.organizer_id;

-- Display event name and organizer name including NULLs.
select e.event_name, o.name
from events e
left join organizers o
on e.organizer_id = o.organizer_id

union

select e.event_name, o.name
from events e
right join organizers o
on e.organizer_id = o.organizer_id;

-- Show records where event has no organizer.
select e.event_name
from events e
left join organizers o
on e.organizer_id = o.organizer_id
where o.organizer_id is null;

-- Show records where organizer has no event.
select o.name
from events e
right join organizers o
on e.organizer_id = o.organizer_id
where e.event_id is null;

-- Display all data with NULL values visible.
select *
from events e
left join organizers o
on e.organizer_id = o.organizer_id

union

select *
from events e
right join organizers o
on e.organizer_id = o.organizer_id;

-- Show event name and organizer name where either is NULL.
select e.event_name, o.name
from events e
left join organizers o
on e.organizer_id = o.organizer_id
where e.event_name is null or o.name is null

union

select e.event_name, o.name
from events e
right join organizers o
on e.organizer_id = o.organizer_id
where e.event_name is null or o.name is null;

-- Display all events and organizers sorted by event name.
select e.event_name, o.name
from events e
left join organizers o
on e.organizer_id = o.organizer_id

union

select e.event_name, o.name
from events e
right join organizers o
on e.organizer_id = o.organizer_id
order by event_name;

-- Show unmatched records from both tables.
select e.event_name, o.name
from events e
left join organizers o
on e.organizer_id = o.organizer_id
where o.organizer_id is null

union

select e.event_name, o.name
from events e
right join organizers o
on e.organizer_id = o.organizer_id
where e.event_id is null;

-- Display event name, organizer name, and budget.
select e.event_name, o.name, e.budget
from events e
left join organizers o
on e.organizer_id = o.organizer_id

union

select e.event_name, o.name, e.budget
from events e
right join organizers o
on e.organizer_id = o.organizer_id;

-- Show records where event_date is NULL or organizer city is NULL.
select e.event_name, o.name
from events e
left join organizers o
on e.organizer_id = o.organizer_id
where e.event_date is null or o.city is null

union

select e.event_name, o.name
from events e
right join organizers o
on e.organizer_id = o.organizer_id
where e.event_date is null or o.city is null;

-- Display all combinations where event or organizer is missing.
select e.event_name, o.name
from events e
left join organizers o
on e.organizer_id = o.organizer_id
where o.organizer_id is null

union

select e.event_name, o.name
from events e
right join organizers o
on e.organizer_id = o.organizer_id
where e.event_id is null;

-- Show all records and replace NULL values using IFNULL.
select ifnull(e.event_name,'na'), ifnull(o.name,'na')
from events e
left join organizers o
on e.organizer_id = o.organizer_id

union

select ifnull(e.event_name,'na'), ifnull(o.name,'na')
from events e
right join organizers o
on e.organizer_id = o.organizer_id;

-- Display event name and organizer name where budget is NULL.
select e.event_name, o.name
from events e
left join organizers o
on e.organizer_id = o.organizer_id
where e.budget is null

union

select e.event_name, o.name
from events e
right join organizers o
on e.organizer_id = o.organizer_id
where e.budget is null;

-- Show events without organizers and organizers without events.
select e.event_name, o.name
from events e
left join organizers o
on e.organizer_id = o.organizer_id
where o.organizer_id is null

union

select e.event_name, o.name
from events e
right join organizers o
on e.organizer_id = o.organizer_id
where e.event_id is null;

-- Display all records ordered by organizer name.
select e.event_name, o.name
from events e
left join organizers o
on e.organizer_id = o.organizer_id

union

select e.event_name, o.name
from events e
right join organizers o
on e.organizer_id = o.organizer_id
order by name;

-- Show records where organizer email is NULL or event budget is NULL.
select e.event_name, o.name
from events e
left join organizers o
on e.organizer_id = o.organizer_id
where o.contact_email is null or e.budget is null

union

select e.event_name, o.name
from events e
right join organizers o
on e.organizer_id = o.organizer_id
where o.contact_email is null or e.budget is null;

-- Display event name and city including unmatched records.
select e.event_name, o.city
from events e
left join organizers o
on e.organizer_id = o.organizer_id

union

select e.event_name, o.city
from events e
right join organizers o
on e.organizer_id = o.organizer_id;

-- Show all records where event_id or organizer_id is NULL.
select e.event_name, o.name
from events e
left join organizers o
on e.organizer_id = o.organizer_id
where e.organizer_id is null or o.organizer_id is null

union

select e.event_name, o.name
from events e
right join organizers o
on e.organizer_id = o.organizer_id
where e.organizer_id is null or o.organizer_id is null;

-- Display all data and mark missing values as 'Not Available'.
select ifnull(e.event_name,'not available'), ifnull(o.name,'not available')
from events e
left join organizers o
on e.organizer_id = o.organizer_id

union

select ifnull(e.event_name,'not available'), ifnull(o.name,'not available')
from events e
right join organizers o
on e.organizer_id = o.organizer_id;

-- Show full join result filtered for Pune organizers or NULL organizers.
select e.event_name, o.name
from events e
left join organizers o
on e.organizer_id = o.organizer_id
where o.city = 'pune' or o.city is null

union

select e.event_name, o.name
from events e
right join organizers o
on e.organizer_id = o.organizer_id
where o.city = 'pune' or o.city is null;

-- ====================================================================================================================================================
#cross join

-- Show all combinations of events and organizers.
select e.event_name, o.name
from events e
cross join organizers o;

-- Display event name with all organizer names.
select e.event_name, o.name
from events e, organizers o;

-- Show total possible combinations of events and organizers.
select count(*)
from events e
cross join organizers o;

-- Display event name and organizer city for all combinations.
select e.event_name, o.city
from events e
cross join organizers o;

-- Show event name and organizer email combinations.
select e.event_name, o.contact_email
from events e
cross join organizers o;

-- Display all combinations where organizer city is Pune.
select e.event_name, o.name
from events e
cross join organizers o
where o.city = 'pune';

-- Show combinations where event budget is greater than 30000.
select e.event_name, o.name
from events e
cross join organizers o
where e.budget > 30000;

-- Display event name and organizer name sorted by event name.
select e.event_name, o.name
from events e
cross join organizers o
order by e.event_name;

-- Show combinations where event date is NULL.
select e.event_name, o.name
from events e
cross join organizers o
where e.event_date is null;

-- Display all combinations with organizer having NULL email.
select e.event_name, o.name
from events e
cross join organizers o
where o.contact_email is null;

-- Show event name and organizer city where city is NULL.
select e.event_name, o.city
from events e
cross join organizers o
where o.city is null;

-- Display combinations of all events with all organizers having NULL city.
select e.event_name, o.name
from events e
cross join organizers o
where o.city is null;

-- Show all event-organizer pairs ordered by organizer name.
select e.event_name, o.name
from events e
cross join organizers o
order by o.name;

-- Display event name and organizer name where event budget is NULL.
select e.event_name, o.name
from events e
cross join organizers o
where e.budget is null;

-- Show combinations filtered by event name starting with 'T'.
select e.event_name, o.name
from events e
cross join organizers o
where e.event_name like 't%';

-- Display all combinations where organizer name starts with 'E'.
select e.event_name, o.name
from events e
cross join organizers o
where o.name like 'e%';

-- Show event and organizer pairs where organizer email is NOT NULL.
select e.event_name, o.name
from events e
cross join organizers o
where o.contact_email is not null;

-- Display all combinations and limit results to first 10 rows.
select e.event_name, o.name
from events e
cross join organizers o
limit 10;

-- Show combinations with event date after '2024-06-01'.
select e.event_name, o.name
from events e
cross join organizers o
where e.event_date > '2024-06-01';

-- Display all event-organizer pairs and count total rows.
select count(*)
from events e
cross join organizers o;




show databases;

use dboperation;

show tables;

select * from employees;

select * from employees 
order by age;

select * from employees
order by age desc 
limit 1 offset 1;

select * from employees


