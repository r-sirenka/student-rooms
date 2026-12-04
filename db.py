import psycopg

def get_connection():
    return psycopg.connect(
        dbname="student_rooms",
        user="postgres",
        password="postgres",
        host="localhost",
        port=5433
    )