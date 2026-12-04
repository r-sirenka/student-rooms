import json
from db import get_connection


class DataLoader:

    def load(self, students_path, rooms_path):
        with open(rooms_path, "r", encoding="utf-8") as file:
            rooms = json.load(file)

        with open(students_path, "r", encoding="utf-8") as file:
            students = json.load(file)

        with get_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute("TRUNCATE TABLE students, rooms;")

                for room in rooms:
                    cursor.execute(
                        "INSERT INTO rooms (id, name) VALUES (%s, %s)",
                        (room["id"], room["name"])
                    )

                for student in students:
                    birthday = student["birthday"][:10] if student["birthday"] else None

                    cursor.execute(
                        "INSERT INTO students (birthday, id, name, room, sex) VALUES (%s, %s, %s, %s, %s)",
                        (
                            birthday,
                            student["id"],
                            student["name"],
                            student["room"],
                            student["sex"]
                        )
                    )