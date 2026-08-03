--Q1
SELECT * FROM students WHERE city='Bengaluru';
-- Q2
SELECT * FROM courses WHERE fee > 5000 ORDER BY fee DESC;
--Q3
SELECT COUNT (*) FROM students;
-- Q5
SELECT students.name, courses.title FROM enrollments JOIN students ON enrollments.student_id = students.id JOIN courses ON enrollments.course_id = courses.id;
-- Q9
SELECT students.name FROM students LEFT JOIN enrollments ON students.id = enrollments.student_id WHERE enrollments.student_id IS NULL;


-- Stopped at Q5.
-- I was about to start Q6 when the timer ended.