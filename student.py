class Student:
    def __init__(self, name, age, course, phone):
        self.name = name
        self.age = age
        self.course = course
        self.phone = phone

    def get_data(self):
        return {
            "Name": self.name,
            "Age": self.age,
            "Course": self.course,
            "Phone": self.phone
        }
