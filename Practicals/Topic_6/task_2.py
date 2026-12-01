class p53:
    def sort_students(self):
        students = [
            {"name": "Charlie", "grade": 75},
            {"name": "Alice", "grade": 95},
            {"name": "Bob", "grade": 85},
            {"name": "Diana", "grade": 60}
        ]

        print("Original list:")
        print(students)

        sorted_by_name = sorted(students, key=lambda item: item["name"])
        print("\nSorted by name:")
        print(sorted_by_name)

        sorted_by_grade = sorted(students, key=lambda item: item["grade"])
        print("\nSorted by grade:")
        print(sorted_by_grade)


app = p53()
app.sort_students()