from sys import argv
from Student import Student
from Utils import Utils


def main():
    if len(argv) < 2:
        print("Please enter file name, example: py lab_03.py lab3.csv")
        return

    file_name = argv[1]
    utils = Utils()
    studentList = utils.loadFromCsv(file_name)

    while True:
        chouse = input("Please specify the action [ C create, U update, D delete, P print,  X exit ] ")
        match chouse:
            case "C" | "c":
                print("New element will be created:")
                name = input("Please enter student name: ")
                phone = input("Please enter student phone: ")
                email = input("Please enter student email: ")
                group = input("Please enter student group: ")
                newStudent = Student(name, phone, email, group)
                studentList.addNewElement(newStudent)
                studentList.printAllList()
            case "U" | "u":
                print("Existing element will be updated:")
                name = input("Please enter name to be updated: ")
                newName = input("Please enter new student name: ")
                newPhone = input("Please enter new student phone: ")
                newEmail = input("Please enter new student email: ")
                newGroup = input("Please enter new student group: ")
                updatedStudent = Student(newName, newPhone, newEmail, newGroup)
                studentList.updateElement(name, updatedStudent)
                studentList.printAllList()
            case "D" | "d":
                print("Element will be deleted")
                name = input("Please enter name to be deleted: ")
                studentList.deleteElement(name)
                studentList.printAllList()
            case "P" | "p":
                print("List will be printed")
                studentList.printAllList()
            case "X" | "x":
                utils.saveToCsv(file_name, studentList)
                print("Exit()")
                break
            case _:
                print("Wrong chouse")


if __name__ == "__main__":
    main()