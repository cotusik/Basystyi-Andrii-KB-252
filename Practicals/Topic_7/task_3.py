class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f"Name: {self.name}, Age: {self.age}"


class p53:
    def run_sorting(self):
        students = [
            Student("John", 20),
            Student("Alice", 18),
            Student("Bob", 22),
            Student("Emma", 19)
        ]

        print("--- Sorted by Age ---")
        sorted_by_age = sorted(students, key=lambda student: student.age)
        for s in sorted_by_age:
            print(s)

        print("\n--- Sorted by Name ---")
        sorted_by_name = sorted(students, key=lambda student: student.name)
        for s in sorted_by_name:
            print(s)


app = p53()
app.run_sorting()