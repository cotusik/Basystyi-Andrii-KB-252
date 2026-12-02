import os
from lab_02 import addNewElement
from lab_02 import deleteElement
from lab_02 import updateElement
from lab_02 import saveToCsv
from lab_02 import loadFromCsv


def test_addNewElement():
    students = [
        {"name": "Chifuyu", "phone": "0631234567", "email": "chifuyu@gmail.com", "group": "CB-252"},
        {"name": "Ken", "phone": "0631234567", "email": "ken@gmail.com", "group": "CB-252"}
    ]
    addNewElement(students, "Draken", "0991112233", "draken@gmail.com", "CB-252")

    assert len(students) == 3
    assert students[1]["name"] == "Draken"
    assert students[1]["phone"] == "0991112233"


def test_deleteElement():
    students = [
        {"name": "Chifuyu", "phone": "0631234567", "email": "chifuyu@gmail.com", "group": "CB-252"},
        {"name": "Ken", "phone": "0631234567", "email": "ken@gmail.com", "group": "CB-252"}
    ]
    result = deleteElement(students, "Ken")
    assert result == True
    assert len(students) == 1
    assert students[0]["name"] == "Chifuyu"

    not_found = deleteElement(students, "Unknown")
    assert not_found == False


def test_updateElement():
    students = [
        {"name": "Chifuyu", "phone": "0631234567", "email": "chifuyu@gmail.com", "group": "CB-252"},
        {"name": "Takemitchy", "phone": "0631234567", "email": "takemitchy@gmail.com", "group": "CB-252"}
    ]
    result = updateElement(students, "Takemitchy", "Baji", "0509998877", "baji@gmail.com", "CB-252")

    assert result == True
    assert len(students) == 2
    assert students[0]["name"] == "Baji"
    assert students[0]["phone"] == "0509998877"

    not_found = updateElement(students, "Unknown", "Test", "123", "t@gmail.com", "CB-252")
    assert not_found == False


def test_save_and_load_csv():
    test_file = "test_data.csv"
    students = [
        {"name": "Chifuyu", "phone": "0631234567", "email": "chifuyu@gmail.com", "group": "CB-252"},
        {"name": "Ken", "phone": "0631234567", "email": "ken@gmail.com", "group": "CB-252"}
    ]

    saveToCsv(test_file, students)
    loaded_students = loadFromCsv(test_file)

    assert len(loaded_students) == 2
    assert loaded_students[0]["name"] == "Chifuyu"
    assert loaded_students[1]["name"] == "Ken"

    os.remove(test_file)