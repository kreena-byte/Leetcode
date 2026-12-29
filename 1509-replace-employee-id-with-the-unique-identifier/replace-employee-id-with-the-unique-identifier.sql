# Write your MySQL query statement below
Select eu.unique_id , e.name
from Employees e 
Left Join EmployeeUNI eu # left join ->> Because we need all employees, even those who don't have a matching unique_id.
ON e.id = eu.id ;