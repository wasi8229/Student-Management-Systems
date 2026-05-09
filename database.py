import sqlite3


class Database:
    def __init__(self):
        self.conn = sqlite3.connect("students.db")
        self.cursor = self.conn.cursor()

        self.cursor.execute('''
        CREATE TABLE IF NOT EXISTS students(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            age TEXT,
            course TEXT,
            phone TEXT
        )
        ''')

        self.conn.commit()

    def insert(self, name, age, course, phone):
        self.cursor.execute(
            "INSERT INTO students VALUES(NULL, ?, ?, ?, ?)",
            (name, age, course, phone)
        )
        self.conn.commit()

    def fetch(self):
        self.cursor.execute("SELECT * FROM students")
        rows = self.cursor.fetchall()
        return rows

    def delete(self, id):
        self.cursor.execute("DELETE FROM students WHERE id=?", (id,))
        self.conn.commit()

    def update(self, id, name, age, course, phone):
        self.cursor.execute(
            "UPDATE students SET name=?, age=?, course=?, phone=? WHERE id=?",
            (name, age, course, phone, id)
        )
        self.conn.commit()

    def search(self, name="", age="", course="", phone=""):
        self.cursor.execute(
            "SELECT * FROM students WHERE name LIKE ? AND age LIKE ? AND course LIKE ? AND phone LIKE ?",
            ('%' + name + '%', '%' + age + '%', '%' + course + '%', '%' + phone + '%')
        )
        rows = self.cursor.fetchall()
        return rows

    def __del__(self):
        self.conn.close()
