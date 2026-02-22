import sqlite3

Connection = sqlite3.connect(":memory:")
Connection.execute("PRAGMA foreign_keys = ON;")
Cursor = Connection.cursor()

Cursor.execute("""
CREATE TABLE student (
    student_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    age INTEGER NOT NULL
)
""")

Cursor.execute("""
CREATE TABLE registered_courses (
    student_id INTEGER NOT NULL,
    course_id INTEGER NOT NULL,
    PRIMARY KEY (student_id, course_id),
    FOREIGN KEY (student_id) REFERENCES student(student_id)
)
""")

Cursor.execute("""
CREATE TABLE grades (
    student_id INTEGER NOT NULL,
    course_id INTEGER NOT NULL,
    grade REAL NOT NULL,
    PRIMARY KEY (student_id, course_id),
    FOREIGN KEY (student_id) REFERENCES student(student_id),
    FOREIGN KEY (student_id, course_id)
        REFERENCES registered_courses(student_id, course_id)
)
""")

Connection.commit()


Studentid = 202502095
Studentname = "Tatiana Yammine"
Studentage = 19

Cursor.execute(
    "INSERT INTO student (student_id, name, age) VALUES (?, ?, ?)",
    (Studentid, Studentname, Studentage)
)

# Changed course IDs to numbers like 350, 311, and 321
Cursor.execute("INSERT INTO registered_courses VALUES (?, ?)", (Studentid, 350))
Cursor.execute("INSERT INTO registered_courses VALUES (?, ?)", (Studentid, 311))
Cursor.execute("INSERT INTO registered_courses VALUES (?, ?)", (Studentid, 321))

# Assigned grades to the course numbers
Cursor.execute("INSERT INTO grades VALUES (?, ?, ?)", (Studentid, 350, 82))
Cursor.execute("INSERT INTO grades VALUES (?, ?, ?)", (Studentid, 311, 89))
Cursor.execute("INSERT INTO grades VALUES (?, ?, ?)", (Studentid, 321, 77))

Connection.commit()


Cursor.execute("""
SELECT student_id, course_id, grade
FROM grades
WHERE student_id = ?
ORDER BY grade DESC
LIMIT 1
""", (Studentid,))

MaxGradeInfo = Cursor.fetchone()
print("Maximum grade (student_id, course_id, grade):", MaxGradeInfo)

Cursor.execute("""
SELECT student_id, AVG(grade)
FROM grades
WHERE student_id = ?
GROUP BY student_id
""", (Studentid,))

AverageGradeInfo = Cursor.fetchone()
print("Average grade (student_id, average):", AverageGradeInfo)

Connection.close()