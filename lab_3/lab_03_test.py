import os
from Student import Student
from StudentList import StudentList
from Utils import Utils


def test_addNewElement():
    studentList = StudentList()
    studentList.addNewElement(Student("Chifuyu", "0631234567", "chifuyu@gmail.com", "CB-252"))
    studentList.addNewElement(Student("Ken", "0631234567", "ken@gmail.com", "CB-252"))
    studentList.addNewElement(Student("Draken", "0991112233", "draken@gmail.com", "CB-252"))

    assert len(studentList.students) == 3
    assert studentList.students[1].name == "Draken"
    assert studentList.students[1].phone == "0991112233"


def test_deleteElement():
    studentList = StudentList()
    studentList.addNewElement(Student("Chifuyu", "0631234567", "chifuyu@gmail.com", "CB-252"))
    studentList.addNewElement(Student("Ken", "0631234567", "ken@gmail.com", "CB-252"))

    result = studentList.deleteElement("Ken")
    assert result == True
    assert len(studentList.students) == 1
    assert studentList.students[0].name == "Chifuyu"

    not_found = studentList.deleteElement("Unknown")
    assert not_found == False


def test_updateElement():
    studentList = StudentList()
    studentList.addNewElement(Student("Chifuyu", "0631234567", "chifuyu@gmail.com", "CB-252"))
    studentList.addNewElement(Student("Takemitchy", "0631234567", "takemitchy@gmail.com", "CB-252"))

    updatedStudent = Student("Baji", "0509998877", "baji@gmail.com", "CB-252")
    result = studentList.updateElement("Takemitchy", updatedStudent)

    assert result == True
    assert len(studentList.students) == 2
    assert studentList.students[0].name == "Baji"
    assert studentList.students[0].phone == "0509998877"

    not_found = studentList.updateElement("Unknown", Student("Test", "123", "t@gmail.com", "CB-252"))
    assert not_found == False


def test_save_and_load_csv():
    test_file = "test_data.csv"
    utils = Utils()

    studentList = StudentList()
    studentList.addNewElement(Student("Chifuyu", "0631234567", "chifuyu@gmail.com", "CB-252"))
    studentList.addNewElement(Student("Ken", "0631234567", "ken@gmail.com", "CB-252"))

    utils.saveToCsv(test_file, studentList)
    loadedList = utils.loadFromCsv(test_file)

    assert len(loadedList.students) == 2
    assert loadedList.students[0].name == "Chifuyu"
    assert loadedList.students[1].name == "Ken"

    os.remove(test_file)