# Write your MySQL query statement below
select s.student_id , s.student_name , su.subject_name , Count(e.student_id) as attended_exams # Count exams for each combination. Unmatched combinations get zero.
From Students s
cross join Subjects su # creates all possible solutions 
left Join Examinations e # Find matching examination records using student_id and subject_name.
On s.student_id = e.student_id and su.subject_name = e.subject_name
Group By s.student_id,s.student_name,su.subject_name 
order by s.student_id, su.subject_name;