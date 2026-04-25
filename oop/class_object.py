'''
OOP stands for Object-Oriented Programming.

Python is an object-oriented language, allowing you to structure your code using classes and objects for better organization and reusability

Python is an object oriented programming language.

Almost everything in Python is an object, with its properties and methods.

A Class is like an object constructor, or a "blueprint" for creating objects.
'''

class New:
    x = 10

n = New()
print(n.x)

class Myclass:
    x = 10

print(Myclass)

class Student:
    name = "Aarya"
    roll = 123

s1 = Student()
print(s1.name)
print(s1.roll)

class Student:
    name = "Aarya"
    roll = 123

s1 = Student()

print("name = ",s1.name)
print("roll = ",s1.roll)

'''
The self Parameter

The self parameter is a reference to the current instance of the class.

It is used to access properties and methods that belong to the class.
'''

class student:
    name = "Aarya"
    roll = 123

    def fun(self):
        print("hello!")
        print("name = ",self.name)
        print("roll no = ",self.roll)

s1 = student()
s1.fun()

class Student:
    name = "aarya"

    def fun(self,roll,marks):
        print("hello")
        print("name = ",self.name)
        print("roll = ",roll)
        print("marks = ",marks)

s1 = Student()
s1.fun(123,99)

class Student:

    name = input("enter the name of student = ")
    roll = int(input("enter the roll no of the student = "))

    def fun(self,marks):
        print("the name = ",self.name)
        print("the roll no of student = ",self.roll)
        print("the marks of student = ",marks)

s1 = Student()
s1.fun(99)


class Add:
    a = int(input("enetr the first value = "))
    b = int (input("enter the second value = "))

    def fun(self):
        print("a = ",self.a)
        print("b = ",self.b)
        sum = self.a+self.b 
        print("the sum of a and b = ",sum)

a = Add()
a.fun()


class Std:
    name = "aarya"
    roll = 123

    def fun(self):
        print("name = ",self.name,"roll no = ",self.roll)

s1 = Std()
s1.fun()


class Student:
    def fun(self,name,roll):
        self.name = name
        self.roll = roll
        print("hello")
        print("name = ",name)
        print("roll no = ",roll)

s1 = Student()
s1.fun("aarya",123)




