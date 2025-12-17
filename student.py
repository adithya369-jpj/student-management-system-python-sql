import sqlite3
def login():
    conn = connect_db()
    cursor = conn.cursor()

    username = input("Username: ")
    password = input("Password: ")

    cursor.execute(
        "SELECT * FROM users WHERE username=? AND password=?",
        (username, password)
    )

    user = cursor.fetchone()
    conn.close()

    if user:
        return True
    else:
        return False


def connect_db():
    return sqlite3.connect("students.db")

def add_student():
    conn = connect_db()
    cursor = conn.cursor()

    id = int(input("Enter ID: "))
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    course = input("Enter Course: ")
    marks = float(input("Enter Marks: "))

    cursor.execute(
        "INSERT INTO students VALUES (?, ?, ?, ?, ?)",
        (id, name, age, course, marks)
    )

    conn.commit()
    conn.close()
    print("Student added successfully")

def view_students():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()

    for row in rows:
        print(row)

    conn.close()

def search_student():
    conn = connect_db()
    cursor = conn.cursor()

    id = int(input("Enter Student ID: "))
    cursor.execute("SELECT * FROM students WHERE id=?", (id,))
    student = cursor.fetchone()

    if student:
        print(student)
    else:
        print("Student not found")

    conn.close()

def update_student():
    conn = connect_db()
    cursor = conn.cursor()

    id = int(input("Enter Student ID: "))
    marks = float(input("Enter New Marks: "))

    cursor.execute("UPDATE students SET marks=? WHERE id=?", (marks, id))
    conn.commit()
    conn.close()

    print("Student updated")

def delete_student():
    conn = connect_db()
    cursor = conn.cursor()

    id = int(input("Enter Student ID: "))
    cursor.execute("DELETE FROM students WHERE id=?", (id,))
    conn.commit()
    conn.close()

    print("Student deleted")
