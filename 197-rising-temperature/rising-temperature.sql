# Write your MySQL query statement below
select w1.id 
from Weather w1
Join Weather w2
on DATEDIFF(w1.recordDate,w2.recordDate) = 1 # the date of the w1 table diff by 1 to w2 table
where w1.temperature > w2.temperature;