from tkinter import *
from tkinter import messagebox
from tkinter import ttk

from database import Database
from student import Student


class StudentManagementSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Management System")
        self.root.geometry("940x520")
        self.root.resizable(False, False)

        self.db = Database()
        self.selected_row = None

        self.name = StringVar()
        self.age = StringVar()
        self.course = StringVar()
        self.phone = StringVar()

        title = Label(self.root, text="Student Management System", font=("Arial", 20, "bold"), bg="#1f3d7a", fg="white",
                      pady=10)
        title.pack(fill=X)

        main_frame = Frame(self.root, bd=4, relief=RIDGE, padx=10, pady=10)
        main_frame.place(x=10, y=60, width=920, height=450)

        left_frame = LabelFrame(main_frame, text="Student Details", font=("Arial", 12, "bold"), bd=3, relief=RIDGE, padx=10, pady=10)
        left_frame.place(x=10, y=10, width=420, height=430)

        right_frame = LabelFrame(main_frame, text="Student List", font=("Arial", 12, "bold"), bd=3, relief=RIDGE, padx=10, pady=10)
        right_frame.place(x=440, y=10, width=460, height=430)

        Label(left_frame, text="Name", font=("Arial", 11, "bold")).grid(row=0, column=0, sticky=W, pady=8, padx=5)
        self.name_entry = Entry(left_frame, textvariable=self.name, font=("Arial", 11), width=28)
        self.name_entry.grid(row=0, column=1, pady=8, padx=5)

        Label(left_frame, text="Age", font=("Arial", 11, "bold")).grid(row=1, column=0, sticky=W, pady=8, padx=5)
        self.age_entry = Entry(left_frame, textvariable=self.age, font=("Arial", 11), width=28)
        self.age_entry.grid(row=1, column=1, pady=8, padx=5)

        Label(left_frame, text="Course", font=("Arial", 11, "bold")).grid(row=2, column=0, sticky=W, pady=8, padx=5)
        self.course_entry = Entry(left_frame, textvariable=self.course, font=("Arial", 11), width=28)
        self.course_entry.grid(row=2, column=1, pady=8, padx=5)

        Label(left_frame, text="Phone", font=("Arial", 11, "bold")).grid(row=3, column=0, sticky=W, pady=8, padx=5)
        self.phone_entry = Entry(left_frame, textvariable=self.phone, font=("Arial", 11), width=28)
        self.phone_entry.grid(row=3, column=1, pady=8, padx=5)

        button_frame = Frame(left_frame, bd=2, relief=RIDGE)
        button_frame.place(x=10, y=220, width=388, height=180)

        add_btn = Button(button_frame, text="Add Student", width=18, command=self.add_student, bg="#4caf50", fg="white", font=("Arial", 10, "bold"))
        add_btn.grid(row=0, column=0, padx=8, pady=10)

        update_btn = Button(button_frame, text="Update Student", width=18, command=self.update_student, bg="#2196f3", fg="white", font=("Arial", 10, "bold"))
        update_btn.grid(row=0, column=1, padx=8, pady=10)

        delete_btn = Button(button_frame, text="Delete Student", width=18, command=self.delete_student, bg="#f44336", fg="white", font=("Arial", 10, "bold"))
        delete_btn.grid(row=1, column=0, padx=8, pady=10)

        clear_btn = Button(button_frame, text="Clear Fields", width=18, command=self.clear_fields, bg="#ff9800", fg="white", font=("Arial", 10, "bold"))
        clear_btn.grid(row=1, column=1, padx=8, pady=10)

        search_btn = Button(button_frame, text="Search Student", width=40, command=self.search_student, bg="#5e35b1", fg="white", font=("Arial", 10, "bold"))
        search_btn.grid(row=2, column=0, columnspan=2, padx=8, pady=10)

        table_frame = Frame(right_frame, bd=2, relief=RIDGE)
        table_frame.place(x=5, y=5, width=440, height=400)

        scroll_x = Scrollbar(table_frame, orient=HORIZONTAL)
        scroll_y = Scrollbar(table_frame, orient=VERTICAL)

        self.student_table = ttk.Treeview(table_frame, columns=("id", "name", "age", "course", "phone"), xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)
        scroll_x.config(command=self.student_table.xview)
        scroll_y.config(command=self.student_table.yview)
        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)

        self.student_table.heading("id", text="ID")
        self.student_table.heading("name", text="Name")
        self.student_table.heading("age", text="Age")
        self.student_table.heading("course", text="Course")
        self.student_table.heading("phone", text="Phone")
        self.student_table['show'] = 'headings'

        self.student_table.column("id", width=50)
        self.student_table.column("name", width=120)
        self.student_table.column("age", width=80)
        self.student_table.column("course", width=120)
        self.student_table.column("phone", width=120)

        self.student_table.pack(fill=BOTH, expand=1)
        self.student_table.bind("<ButtonRelease-1>", self.on_row_select)

        self.display_students()

    def add_student(self):
        if not self.name.get() or not self.age.get() or not self.course.get() or not self.phone.get():
            messagebox.showwarning("Required Fields", "Please fill all fields before adding a student.")
            return

        new_student = Student(self.name.get().strip(), self.age.get().strip(), self.course.get().strip(), self.phone.get().strip())
        self.db.insert(new_student.name, new_student.age, new_student.course, new_student.phone)

        messagebox.showinfo("Success", "Student added successfully.")
        self.display_students()
        self.clear_fields()

    def display_students(self):
        for item in self.student_table.get_children():
            self.student_table.delete(item)

        rows = self.db.fetch()
        for row in rows:
            self.student_table.insert('', END, values=row)

    def on_row_select(self, event):
        selected = self.student_table.focus()
        if not selected:
            return

        row_data = self.student_table.item(selected)['values']
        if not row_data:
            return

        self.selected_row = row_data
        self.name.set(row_data[1])
        self.age.set(row_data[2])
        self.course.set(row_data[3])
        self.phone.set(row_data[4])

    def delete_student(self):
        if self.selected_row:
            self.db.delete(self.selected_row[0])
            messagebox.showinfo("Deleted", "Student deleted successfully.")
            self.display_students()
            self.clear_fields()
            self.selected_row = None
        else:
            messagebox.showwarning("Selection Error", "Please select a student row to delete.")

    def update_student(self):
        if self.selected_row:
            if not self.name.get() or not self.age.get() or not self.course.get() or not self.phone.get():
                messagebox.showwarning("Required Fields", "Please fill all fields before updating the student.")
                return

            self.db.update(
                self.selected_row[0],
                self.name.get().strip(),
                self.age.get().strip(),
                self.course.get().strip(),
                self.phone.get().strip()
            )
            messagebox.showinfo("Updated", "Student updated successfully.")
            self.display_students()
            self.clear_fields()
            self.selected_row = None
        else:
            messagebox.showwarning("Selection Error", "Please select a student row to update.")

    def search_student(self):
        rows = self.db.search(
            self.name.get().strip(),
            self.age.get().strip(),
            self.course.get().strip(),
            self.phone.get().strip()
        )

        for item in self.student_table.get_children():
            self.student_table.delete(item)

        for row in rows:
            self.student_table.insert('', END, values=row)

    def clear_fields(self):
        self.name.set("")
        self.age.set("")
        self.course.set("")
        self.phone.set("")
        self.selected_row = None


if __name__ == "__main__":
    root = Tk()
    app = StudentManagementSystem(root)
    root.mainloop()
