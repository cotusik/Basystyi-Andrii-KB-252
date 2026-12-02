import csv
from sys import argv


def printAllList(students):
    for elem in students:
        strForPrint = (
            "Student name is " + elem["name"] +
            ", Phone is " + elem["phone"] +
            ", Email is " + elem["email"] +
            ", Group is " + elem["group"]
        )
        print(strForPrint)
    return


def addNewElement(students, name, phone, email, group):
    newItem = {"name": name, "phone": phone, "email": email, "group": group}
    insertPosition = 0
    for item in students:
        if name > item["name"]:
            insertPosition += 1
        else:
            break
    students.insert(insertPosition, newItem)
    print("New element has been added")
    return


def deleteElement(students, name):
    deletePosition = -1
    for item in students:
        if name == item["name"]:
            deletePosition = students.index(item)
            break
    if deletePosition == -1:
        print("Element was not found")
        return False
    else:
        print("Delete position " + str(deletePosition))
        del students[deletePosition]
        return True


def updateElement(students, name, newName, newPhone, newEmail, newGroup):
    updatePosition = -1
    for item in students:
        if name == item["name"]:
            updatePosition = students.index(item)
            break

    if updatePosition == -1:
        print("Element was not found")
        return False

    del students[updatePosition]

    updatedItem = {
        "name": newName,
        "phone": newPhone,
        "email": newEmail,
        "group": newGroup
    }

    insertPosition = 0
    for item in students:
        if newName > item["name"]:
            insertPosition += 1
        else:
            break

    students.insert(insertPosition, updatedItem)
    print("Element has been updated")
    return True


def loadFromCsv(file_name):
    students = []
    with open(file_name, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            addNewElement(students, row["name"], row["phone"], row["email"], row["group"])
    return students


def saveToCsv(file_name, students):
    with open(file_name, "w", newline="", encoding="utf-8") as csvfile:
        fieldnames = ["name", "phone", "email", "group"]
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        for elem in students:
            writer.writerow(elem)
    print("Data saved to " + file_name)
    return


def main():
    if len(argv) < 2:
        print("Please enter file name, example: python lab_02.py lab2.csv")
        return

    file_name = argv[1]
    students = loadFromCsv(file_name)

    while True:
        chouse = input("Please specify the action [ C create, U update, D delete, P print,  X exit ] ")
        match chouse:
            case "C" | "c":
                print("New element will be created:")
                name = input("Please enter student name: ")
                phone = input("Please enter student phone: ")
                email = input("Please enter student email: ")
                group = input("Please enter student group: ")
                addNewElement(students, name, phone, email, group)
                printAllList(students)
            case "U" | "u":
                print("Existing element will be updated:")
                name = input("Please enter name to be updated: ")
                newName = input("Please enter new student name: ")
                newPhone = input("Please enter new student phone: ")
                newEmail = input("Please enter new student email: ")
                newGroup = input("Please enter new student group: ")
                updateElement(students, name, newName, newPhone, newEmail, newGroup)
                printAllList(students)
            case "D" | "d":
                print("Element will be deleted")
                name = input("Please enter name to be deleted: ")
                deleteElement(students, name)
                printAllList(students)
            case "P" | "p":
                print("List will be printed")
                printAllList(students)
            case "X" | "x":
                saveToCsv(file_name, students)
                print("Exit()")
                break
            case _:
                print("Wrong chouse")


if __name__ == "__main__":
    main()