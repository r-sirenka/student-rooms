SELECT r.name,
count(s.id) as count_students
FROM rooms r
LEFT JOIN students s
ON r.id = s.room
GROUP BY r.id;


SELECT r.name, AVG(EXTRACT (YEAR FROM AGE(CURRENT_DATE, s.birthday))) as average_age
FROM rooms r
JOIN students s
ON r.id = s.room
WHERE s.birthday IS NOT NULL
GROUP BY r.id
ORDER BY average_age ASC
LIMIT 5;


SELECT r.name, 
MAX(EXTRACT (YEAR FROM AGE(CURRENT_DATE, s.birthday))) 
- MIN(EXTRACT (YEAR FROM AGE(CURRENT_DATE, s.birthday))) AS age_difference
FROM rooms r
JOIN students s
ON r.id = s.room
WHERE s.birthday IS NOT NULL
GROUP BY r.id
ORDER BY age_difference DESC
LIMIT 5;


SELECT r.name
FROM rooms r
JOIN students s
ON r.id = s.room
GROUP BY r.id
HAVING COUNT(DISTINCT sex) > 1;