'''
The __init__() Method
All classes have a built-in method called __init__(), 
which is always executed when the class is being initiated.

The __init__() method is used to assign values to object properties, 
or to perform operations that are necessary when the object is being created
'''


class Student:
    def fun(self,name,roll):
        self.name = name
        self.roll = roll
        print("hello")
        print("name = ",name)
        print("roll no = ",roll)

s1 = Student()
s1.fun("aarya",123)


class Student:
    def __init__(self,name,roll,marks):
        self.name = name 
        self.roll = roll
        self.marks = marks 

        print("name = ",name)
        print("roll no = ",roll)
        print("marks = ",marks)

s1 = Student("aarya",123,99)
s2 = Student("sakshi",172,98)

class Stud:
    name = "aarya"
    roll = 123

    def __init__(self):
        print("name = ",self.name)
        print("roll no = ",self.roll)

s = Stud()

class person:
    def __init__(self,name,age):
        self.name = name 
        self.age = age 

p = person("aarya",20)
print(p.name)
print(p.age)

class student:
    def __init__(self,name,id):
        self.id = id
        self.name = name

    def displsy(self):
        print("ID = %d, name = %c" % (self.id,self.name))

a1 = student("aarya",123)
a1.displsy()
a2 = student("sakshi",172)
a2.displsy()

class student:
    count = 0

    def __init__(self):
        student.count = student.count + 1

s1 = student()
s2 = student()
s3 = student()
s4 = student()
s5 = student()
s6 = student()

print("the studeny count = ",student.count)

class student:
    def __init__(self):
        print("hii iam non-paramitarized constructor")

    def info(self):
        print("name = aarya")
        print("roll no = 123")

s1 = student()
s1.info()