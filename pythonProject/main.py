import random
import uuid
import mysql.connector
from faker import Faker

fake = Faker()

def generate_student_record() -> tuple:
    student_id = str(uuid.uuid4())
    name = fake.name()
    age = random.randint(15, 22)
    gender = random.choice(["Male", "Female"])
    math_score = random.randint(0, 100)
    reading_score = random.randint(0, 100)
    writing_score = random.randint(0, 100)
    return (student_id, name, age, gender, math_score, reading_score, writing_score)

def insert_students(
    host: str,
    user: str,
    password: str,
    database: str,
    total_rows: int = 1_000_000,
    batch_size: int = 10_000
):
    connection = mysql.connector.connect(
        host=host,
        user=user,
        password=password,
        database=database
    )
    cursor = connection.cursor()

    insert_query = """
        INSERT INTO students_performance
        (id, name, age, gender, math_score, reading_score, writing_score)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """

    for i in range(0, total_rows, batch_size):
        batch = [generate_student_record() for _ in range(batch_size)]
        cursor.executemany(insert_query, batch)
        connection.commit()
        print(f"✅ Inserted {min(i + batch_size, total_rows)} / {total_rows} rows into students_performance")

    cursor.close()
    connection.close()
    print("🎉 Students table insertion complete!")


def generate_course_record():
    course_id = str(uuid.uuid4())
    course_name = random.choice([
        "Math", "History", "Physics", "Biology", "Programming",
        "Economics", "Literature", "Art", "Chemistry", "Philosophy"
    ])
    instructor = fake.name()
    difficulty = random.choice(["Beginner", "Intermediate", "Advanced"])
    return (course_id, course_name, instructor, difficulty)

def insert_courses(
    host: str,
    user: str,
    password: str,
    database: str,
    total_rows: int = 1_000_000,
    batch_size: int = 10_000
):
    connection = mysql.connector.connect(
        host=host,
        user=user,
        password=password,
        database=database
    )
    cursor = connection.cursor()

    insert_query = """
        INSERT INTO courses (id, course_name, instructor, difficulty)
        VALUES (%s, %s, %s, %s)
    """

    for i in range(0, total_rows, batch_size):
        batch = [generate_course_record() for _ in range(batch_size)]
        cursor.executemany(insert_query, batch)
        connection.commit()
        print(f"✅ Inserted {min(i + batch_size, total_rows)} / {total_rows} rows into courses")

    cursor.close()
    connection.close()
    print("🎉 Courses table insertion complete!")


def generate_enrollment_record(student_ids, course_ids):
    enroll_id = str(uuid.uuid4())
    student_id = random.choice(student_ids)
    course_id = random.choice(course_ids)
    grade = random.randint(0, 100)
    return (enroll_id, student_id, course_id, grade)

def insert_enrollments(
    host: str,
    user: str,
    password: str,
    database: str,
    total_rows: int = 1_000_000,
    batch_size: int = 10_000
):
    connection = mysql.connector.connect(
        host=host,
        user=user,
        password=password,
        database=database
    )
    cursor = connection.cursor()

    cursor.execute("SELECT id FROM students_performance LIMIT 100000;")
    student_ids = [row[0] for row in cursor.fetchall()]
    cursor.execute("SELECT id FROM courses LIMIT 100000;")
    course_ids = [row[0] for row in cursor.fetchall()]

    insert_query = """
        INSERT INTO enrollments (id, student_id, course_id, grade)
        VALUES (%s, %s, %s, %s)
    """

    for i in range(0, total_rows, batch_size):
        batch = [generate_enrollment_record(student_ids, course_ids) for _ in range(batch_size)]
        cursor.executemany(insert_query, batch)
        connection.commit()
        print(f"✅ Inserted {min(i + batch_size, total_rows)} / {total_rows} rows into enrollments")

    cursor.close()
    connection.close()
    print("🎉 Enrollments table insertion complete!")


if __name__ == "__main__":

    print("\n🔹 Починаємо вставку у courses...")
    insert_courses(
        host="127.0.0.1",
        user="root",
        password="MySQL_Student123",
        database="practice2",
        total_rows=1_000_000,
        batch_size=10_000
    )

    print("\n🔹 Починаємо вставку у enrollments...")
    insert_enrollments(
        host="127.0.0.1",
        user="root",
        password="MySQL_Student123",
        database="practice2",
        total_rows=1_000_000,
        batch_size=10_000
    )

    print("\n🎯 Усі таблиці успішно створено та заповнено!")
