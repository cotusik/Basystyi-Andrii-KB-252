class StudentList:
    def __init__(self):
        self.students = []

    def printAllList(self):
        for elem in self.students:
            strForPrint = (
                "Student name is " + elem.name +
                ", Phone is " + elem.phone +
                ", Email is " + elem.email +
                ", Group is " + elem.group
            )
            print(strForPrint)

    def addNewElement(self, student):
        insertPosition = 0
        for item in self.students:
            if student.name > item.name:
                insertPosition += 1
            else:
                break
        self.students.insert(insertPosition, student)
        print("New element has been added")

    def deleteElement(self, name):
        deletePosition = -1
        for item in self.students:
            if name == item.name:
                deletePosition = self.students.index(item)
                break
        if deletePosition == -1:
            print("Element was not found")
            return False
        else:
            print("Delete position " + str(deletePosition))
            del self.students[deletePosition]
            return True

    def updateElement(self, name, newStudent):
        updatePosition = -1
        for item in self.students:
            if name == item.name:
                updatePosition = self.students.index(item)
                break

        if updatePosition == -1:
            print("Element was not found")
            return False

        del self.students[updatePosition]

        insertPosition = 0
        for item in self.students:
            if newStudent.name > item.name:
                insertPosition += 1
            else:
                break

        self.students.insert(insertPosition, newStudent)
        print("Element has been updated")
        return True