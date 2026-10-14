list = [
    {"name": "Chifuyu",    "phone": "0631234567", "email": "chifuyu@gmail.com",    "group": "CB-252"},
    {"name": "Ken",        "phone": "0631234567", "email": "ken@gmail.com",        "group": "CB-252"},
    {"name": "Manjirou",   "phone": "0631234567", "email": "manjirou@gmail.com",   "group": "CB-252"},
    {"name": "Takemitchy", "phone": "0631234567", "email": "takemitchy@gmail.com", "group": "CB-252"}
]

def printAllList():
    for elem in list:
        strForPrint = (
            f"Student name: {elem['name']}, "
            f"Phone: {elem['phone']}, "
            f"Email: {elem['email']}, "
            f"Group: {elem['group']}"
        )
        print(strForPrint)
    return

def addNewElement():
    name = input("Please enter student name: ")
    phone = input("Please enter student phone: ")
    email = input("Please enter student email: ")
    group = input("Please enter student group: ")

    newItem = {"name": name, "phone": phone, "email": email, "group": group}

    insertPosition = 0
    for item in list:
        if name > item["name"]:
            insertPosition += 1
        else:
            break

    list.insert(insertPosition, newItem)
    print("New element has been added")
    return

def deleteElement():
    name = input("Please enter name to be deleted: ")
    deletePosition = -1

    for item in list:
        if name == item["name"]:
            deletePosition = list.index(item)
            break

    if deletePosition == -1:
        print("Element was not found")
    else:
        print("Delete position " + str(deletePosition))
        del list[deletePosition]
    return

def updateElement():
    name = input("Please enter name to be updated: ")
    updatePosition = -1

    for item in list:
        if name == item["name"]:
            updatePosition = list.index(item)
            break

    if updatePosition == -1:
        print("Element was not found")
        return

    del list[updatePosition]

    print(f"Enter new data for {name}:")
    newName = input("Please enter new student name: ")
    newPhone = input("Please enter new student phone: ")
    newEmail = input("Please enter new student email: ")
    newGroup = input("Please enter new student group: ")

    updatedItem = {
        "name": newName,
        "phone": newPhone,
        "email": newEmail,
        "group": newGroup
    }

    insertPosition = 0
    for item in list:
        if newName > item["name"]:
            insertPosition += 1
        else:
            break

    list.insert(insertPosition, updatedItem)
    print("Element has been successfully updated")
    return

def main():
    while True:
        chouse = input("Please specify the action [ C create, U update, D delete, P print,  X exit ] ")
        match chouse:
            case "C" | "c":
                print("New element will be created:")
                addNewElement()
                printAllList()
            case "U" | "u":
                print("Existing element will be updated:")
                updateElement()
                printAllList()
            case "D" | "d":
                print("Element will be deleted")
                deleteElement()
                printAllList()
            case "P" | "p":
                print("List will be printed")
                printAllList()
            case "X" | "x":
                print("Exit()")
                break
            case _:
                print("Wrong chouse")

main()