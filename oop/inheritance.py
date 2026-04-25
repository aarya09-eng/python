'''
Python Inheritance
Inheritance allows us to define a class that inherits all the methods and properties from another class.

Parent class is the class being inherited from, also called base class.

Child class is the class that inherits from another class, also called derived class.
'''
# single inheritance

class Base:
    def fun1(self):
        print("I am the base calss")

class Derv(Base):
    def fun2(self):
        print("i am derived class")

d = Derv()
d.fun1()
d.fun2()

class rectangle:
    def get(self):
        self.a = int(input("enetr the value of a = "))
        self.b = int(input("enter the value of b = "))

class sum(rectangle):
    def dis(self):
        print("sum = ",self.a+self.b)
    
a = sum()
a.get()
a.dis() 

class rectangle:
    def rec_area(self):
        lenght = int(input("enetr the lenght = "))
        breath = int(input("enter the breath = "))
        area = lenght*breath
        print("the area of rectangle = ",area)

class square(rectangle):
    def sq_area(self):
        side = int(input("enetr the lenght = "))
        area = side*side
        print("the area of square = ",area)

s = square()
s.rec_area()
s.sq_area()

# multiple inheritance

class base1:
    def fun1(self):
        print("i am the first base class")

class base2:
    def fun2(self):
        print("i am the second base class")

class derived(base1,base2):
    def fun3(self):
        print("iam the multiple derived class") 

d = derived()
d.fun1()
d.fun2()
d.fun3()

class rectangle:
    def __init__(self,lenght,breath):
        self.lenght = lenght
        self.breath = breath

    def dis1(self):
        print("the value of a = ",self.lenght)
        print("thr value of b = ",self.breath)

class square: 
    def __init__(self,side):
        self.side = side

    def dis2(self):
        print("the value of side = ",self.side)

class area(rectangle,square):

    def __init__(self, lenght, breath,side):
        rectangle.__init__(self,lenght,breath)
        square.__init__(self,side)
      
    def cal(self):
        self.rarea = self.lenght*self.breath
        self.sarea = self.side*self.side

    def dis3(self):
        print("the area of rectangle = ",self.rarea)
        print("the area of square = ",self.sarea)

a = area(2,4,2)
a.dis1()
a.dis2()
a.cal()
a.dis3()

class father:
    def __init__(self,fname,fage):
        self.fname = fname 
        self.fage = fage 

    def dis1(self):
        print("the name of father = ",self.fname)
        print("the age of father = ",self.fage)

class mother: 
    def __init__(self,mname,mage):
        self.mname = mname 
        self.mage = mage 

    def dis2(self):
        print("the name of mother = ",self.mname)
        print("the age of mother = ",self.mage)

class son(father,mother):
    def __init__(self,fname,fage,mname,mage,sname,sage):
        father.__init__(self,fname,fage)
        mother.__init__(self,mname,mage)
        self.sname = sname
        self.sage = sage
    def dis3(self):
        print("the name of son = ",self.sname)
        print("the age of son = ",self.sage)

s = son("ketan",45,"disha",42,"aarya",20)
s.dis1()
s.dis2()
s.dis3()


# multilevel inheritance

class Base1:
    def fun1(self):
        print("the base class")

class base2(Base1):
    def fun2(self):
        print("the calss derived from base 1")

class der(base2):
    def fun3(self):
        print("the final derived class of nultilevel inheritance")

d = der()
d.fun1()
d.fun2()
d.fun3()


class university:
    def __init__(self,name,city):
        self.name = name 
        self.city = city

    def dis1(self):
        print("the university name = ",self.name)
        print("the city of university = ",self.city)

class department(university):
    def __init__(self,name,city,branch,year):
        university.__init__(self,name,city)
        self.branch = branch
        self.year = year

    def dis2(self):
        print("the branch of student = ",self.branch)
        print("the year of student = ",self.year)

class student(department):
    def __init__(self,name,city,branch,year,sname,roll):
        department.__init__(self,name,city,branch,year)
        self.sname = sname
        self.roll = roll

    def dis3(self):
        print("the name of student = ",self.sname)
        print("the roll no of student = ",self.roll)

s = student("rajaram","kolhapur","cse",2,"aarya",123)
s.dis1()
s.dis2()
s.dis3()


# heirarchical inheritance 

class base:
    def fun1(self):
        print("i am the base class")

class der1(base):
    def fun2(self):
        print("i am the first derived class")

class der2(base):
    def fun3(self):
        print("i am the second derived class")

d1 = der1()
d2 = der2()

d1.fun1()
d1.fun2()
d2.fun1()
d2.fun3()


class transport:
    def fun1(self):
        print("the mode of transport")

class car(transport):
    def fun2(self):
        print("my mode of transport is car")

class plane(transport):
    def fun3(self):
        print("my mode of transport is plane")

class flight(transport):
    def fun4(self):
        print("my mode of transport is aeroplane")

c = car()
p = plane()
f = flight()

c.fun1()
c.fun2()
p.fun1()
p.fun3()
f.fun1()
f.fun4()

# hybrid inheritance

class person:
    def fun1(self,age):
        self.age = age 
        print("the age of person = ",self.age)

class student(person):
    def fun2(self,roll):
        self.roll = roll
        print("the roll of the student = ",self.roll)

class teacher(person):
    def fun3(self,id):
        self.id = id
        print("the id of the teacher = ",self.id)

class record(student,teacher):
    def fun4(self,name):
        self.name = name
        print("the name of university =  ",name)

s = student()
t = teacher()
r = record()

s.fun1(23)
s.fun2(123)
t.fun3(54465)
r.fun4("d y patil")