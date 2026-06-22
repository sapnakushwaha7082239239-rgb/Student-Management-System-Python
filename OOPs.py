#1st example... related to class and objects and constructor and method..
class Student:
    def __init__(self, name, age):  #constructor method
        self.name = name 
        self.age = age
    
    def display(self):               #instance method   
        print("Name:", self.name)
        print("Age:", self.age)

s1 = Student("Sapna",20)
s1.display()






# 2nd example ...
class Car:
    def __init__(self,brand):    #constructor
        self.brand = brand 
    def show(self):                #instance method 
        print("Brand:", self.brand)

c1 = Car("BMW")
c1.show()





#3rd example...
class Demo:
    def show(self):         #instance method
        print("Hello")

d1 = Demo()
d1.show()


#4th example...
class Student :
    def __init__(self,name,age):
        self.name = name 
        self.age = age



s1 = Student("Sapna Saini",20)
print(s1.name)
print(s1.age)





#5th example...
class Car:
    def __init__(self,brand,color):
        self.brand = brand 
        self.color = color

    def display(self):
        print("Brand : ", self.brand)
        print("Color: ", self.color)

c1 = Car("BMW","Black")
c1.display()




#with different method...
class Car:
    def __init__(self,brand,color):
        self.brand = brand 
        self.color = color



c1 = Car("BMW","Black")
print("Brand : ", c1.brand )
print("Color: ", c1.color)



#6th example....
class Student:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    
    def show(self):
        print("Name : ", self.name)
        print("Age : ", self.age)

s1 = Student("kiran ",20)
s1.show()


#based on Encapsulation concept...
"""
class Bank:
    def __init__(self,balance):
        self.__balance = balance  #private attribute

b1 = Bank(1000)
print(b1.__balance)    """   #error 
 
#using get method to access private attribute...

class Bank:
    def __init__(self,balance):
        self.__balance = balance  #private attribute
    
    def get_balance(self):
        return self.__balance
    
    def deposit(self,amount):
        self.__balance += amount

b1 = Bank(1000)
b1.deposit(2000)
print(b1.get_balance())   


#practice problem...
class Student:
    def __init__(self,marks):
        self.__marks = marks
    def get_marks(self):
        return self.__marks
    def add_marks(self,additional_marks):
        self.__marks += additional_marks
s1 = Student(700)
s1.add_marks(100)
print(s1.get_marks())

#inheritance concept...
class Animal:
    def sound(self):
        print("Animal makes sound ")


class Dog(Animal):
     def bark(self):
         print("Dog barks")

d = Dog()
d.sound()
d.bark()


#constructor inheritance...
class Animal:
    def __init__(self,name):
        self.name = name 

class Dog(Animal):
    pass 

d = Dog("Tommy")
print(d.name)


#child constructor override....
class Animal:
    def __init__(self,name):
        self.name = name
    
class Dog(Animal):
    def __init__(self,name,breed):
        super().__init__(name)
        self.breed = breed

d = Dog("Tommy","Bulldog")
print(d.name)
print(d.breed)



#practice problem...

class vehicle:
    def __init__(self,brand):
        self.brand = brand
    
class Car(vehicle):
    def __init__(self,brand,model):
        super().__init__(brand)
        self.model = model

d = Car("xyz","efg")
print(d.brand)
print(d.model)


#practice problem...

class Shape:
    def area(self):
        print("Area of shape")  
class Square(Shape):
    def area(self):
        print("Area of square"  )
class Circle(Shape):
    def area(self):
        print("Area of circle"    )
s1 = Square()
s2 = Circle()
s1.area()
s2.area()

#Abstraction...
from abc import ABC, abstractmethod

class Animal(ABC):
    @abstractmethod
    def sound(self):
        pass
class Dog(Animal):
    def sound(self):
        print("Bark ")
d = Dog()
d.sound()


#instance and class variable...
class Car:
    wheels = 4
    def __init__(self,brand,color):
        self.brand = brand 
        self.color = color
c1 = Car("BMW","Black")
print("Wheels : ", Car.wheels)
print("Brand : ", c1.brand) 
print("Color : ", c1.color)

#class method...
class Student:
    college = "ABC"

    @classmethod
    def show_college(cls):
        print(cls.college)
Student.show_college()

#static method...
class Calculator:
    @staticmethod
    def add(a,b):
        return a + b
print(Calculator.add(10,20))


#normal method, class method and static method...
class Employee:
    company = "Google"
    def show_employee(self,name):
        print("Name : ", name)  
    @classmethod
    def show_company(cls):
        print("Company : ", cls.company)
    @staticmethod
    def greet():
        print("Welcome to the company")
e1 = Employee()
e1.show_employee("Sapna")
Employee.show_company()
Employee.greet()

#special methods...
class Student:
    def __init__(self,name):
        self.name = name 
    def __str__(self):
        return self.name
s1 = Student("Sapna")
print(s1)

#Practice Problem...
class Car:
    def __init__(self,brand,color):
        self.brand = brand 
        self.color = color
    def __str__(self):
        return self.brand +" "+self.color
    
c1 = Car("BMW","Black")
print(c1)

#Another example...
class Student:
    def __init__(self,name):
        self.name = name
    def __len__(self):
        return len(self.name)
s1 = Student("Sapna")
print(len(s1))

#Operator Overloading...
class Number:
    def __init__(self,value):
        self.value = value 
    def __add__(self,other):
        return self.value + other.value
n1 = Number(10)
n2 = Number(20)
print(n1+n2)

#composition example...
class Engine:
    def start(self):
        print("Engine Started...")

class Car:
    def __init__(self):
        self.engine = Engine()

    def start_car(self):
        self.engine.start()
c = Car()
c.start_car()

#Another Example...
class Book:
    def read(self):
        print("Reading Book..." )
class Library:
    def __init__(self):
        self.book = Book()
    def read_book(self):
        self.book.read()
l = Library()
l.read_book()


#@property decorator...
class Student:
    def __init__(self,marks):
        self.marks = marks
    @property
    def percentage(self):
        return self.marks
s1 = Student(90)
print(s1.percentage)

#another example...
class Rectangle:
    def __init__(self,Length,width):
        self.Length = Length
        self.width = width
    @property
    def area(self):
        return self.Length * self.width
r1 = Rectangle(5,3)
print(r1.area)

        
        


