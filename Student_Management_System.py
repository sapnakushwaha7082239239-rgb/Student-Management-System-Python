#oops concepts......................................................
class Student:
    def __init__(self,name,age,course):
        self.name = name
        self.age = age
        self.course = course
    def show_details(self):
        print("Name :",self.name)
        print("Age :",self.age)
        print("Course: ",self.course)


students = []

n = int(input("enter the number : "))

for i in range(n):                             #user input details ..........
    name = input("Enter Name: ")
    age = int(input("Enter age:  "))
    course = input("Enter course name:")

    s = Student(name,age,course)
    students.append(s)

print("Total Students: ",len(students))

for student in students:                       #searching detail by user input...........
    student.show_details()
    print()
found = 0
search_name = input("Enter the name: ")
for student in students:
    if (student.name == search_name):
        student.show_details()
        found = 1
        break                                 #using break statement....
if(found == 0):
    print("There is no any record related to this name")

# file handling.................................................

with open("Students.txt","a") as file:
    file.write(f"{"name"} | {"age"} | {"course"}\n")
    file.write(f"{"hina"} | {13} | {"btech"}\n")
    file.write(f"{"rina"} | {23} | {"btech"}\n")

with open("Students.txt","r") as file:
    for line in file:
        print(line.strip())

def search_student():                        #searching in file handling......................
    name_to_search = input("Enter student name to search: ")

    found = False

    with open("students.txt", "r") as file:
        for line in file:
            if name_to_search.lower() in line.lower():
                print("Student Found:")
                print(line.strip())
                found = True

    if not found:
        print("Student not found!")


#deletion in file handling.......................................
def delete_student():
    name_to_delete = input("Enter student name to delete: ")

    updated_data = []

    found = False

    with open("students.txt", "r") as file:
        for line in file:
            if name_to_delete.lower() not in line.lower():
                updated_data.append(line)
            else:
                found = True

    with open("students.txt", "w") as file:
        file.writelines(updated_data)

    if found:
        print("Student deleted successfully!")
    else:
        print("Student not found!")
   



    
