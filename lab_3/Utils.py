import csv
from Student import Student
from StudentList import StudentList


class Utils:
    def loadFromCsv(self, file_name):
        studentList = StudentList()
        with open(file_name, "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                student = Student(row["name"], row["phone"], row["email"], row["group"])
                studentList.addNewElement(student)
        return studentList

    def saveToCsv(self, file_name, studentList):
        with open(file_name, "w", newline="", encoding="utf-8") as csvfile:
            fieldnames = ["name", "phone", "email", "group"]
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()
            for elem in studentList.students:
                writer.writerow({
                    "name": elem.name,
                    "phone": elem.phone,
                    "email": elem.email,
                    "group": elem.group
                })
        print("Data saved to " + file_name)