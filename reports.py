from db import get_connection

class ReportRepository:

    def get_room_student_counts(self):
        with get_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    """SELECT r.name,
                    COUNT(s.id) AS count_students
                    FROM rooms r
                    LEFT JOIN students s
                    ON r.id = s.room
                    GROUP BY r.id;"""
                )

                result = cursor.fetchall()

        formatted_result = []

        for row in result:
            item = {
                "room": row[0],
                "count_students": row[1]
            }
            formatted_result.append(item)
        
        return formatted_result

    def get_rooms_with_lowest_average_age(self):
        with get_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    """SELECT r.name,
                    AVG(EXTRACT(YEAR FROM AGE(CURRENT_DATE, s.birthday))) AS average_age
                    FROM rooms r
                    JOIN students s
                    ON r.id = s.room
                    WHERE s.birthday IS NOT NULL
                    GROUP BY r.id
                    ORDER BY average_age ASC
                    LIMIT 5;"""
                )

                result = cursor.fetchall()

        formatted_result = []

        for row in result:
            item = {
                "room": row[0],
                "average_age": float(row[1])
            }
            formatted_result.append(item)

        return formatted_result

    def get_rooms_with_largest_age_difference(self):
        with get_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    """SELECT r.name,
                    MAX(EXTRACT(YEAR FROM AGE(CURRENT_DATE, s.birthday)))
                    - MIN(EXTRACT(YEAR FROM AGE(CURRENT_DATE, s.birthday))) AS age_difference
                    FROM rooms r
                    JOIN students s
                    ON r.id = s.room
                    WHERE s.birthday IS NOT NULL
                    GROUP BY r.id
                    ORDER BY age_difference DESC
                    LIMIT 5;"""
                )

                result = cursor.fetchall()

        formatted_result = []

        for row in result:
            item = {
                "room": row[0],
                "age_difference": int(row[1])
            }
            formatted_result.append(item)

        return formatted_result

    def get_rooms_with_mixed_sex_students(self):
        with get_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    """SELECT r.name
                    FROM rooms r
                    JOIN students s
                    ON r.id = s.room
                    GROUP BY r.id
                    HAVING COUNT(DISTINCT s.sex) > 1;"""
                )

                result = cursor.fetchall()

        formatted_result = []

        for row in result:
            item = {
                "room": row[0]
            }
            formatted_result.append(item)

        return formatted_result