# Write your MySQL query statement below
select v.customer_id , COUNT(v.visit_id) as count_no_trans
from Visits v
Left join Transactions t
On v.visit_id = t.visit_id 
where t.transaction_id is NULL
Group BY v.customer_id ;