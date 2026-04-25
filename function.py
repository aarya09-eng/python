# Creating a Function

def hello():
    print("hello world")
    print("this is a python program")

hello()

def add():
    a = int(input("enetr the first number = "))
    b = int(input("enetr the second number = "))

    c = a+b
    print("the sum of two numbers = ",c)

add()

# function arguments

def add(a,b):
    return a+b

print("the sum of numbers = ",add(4,5))


def fun(x):
    print(x + " is my name")

fun("aarya")
fun("sakshi")


def fun(fname,lname):
    print(fname + " ketan " +lname)

fun("aarya","dharme")


def fun(name = "aarya"):
    print("hello ",name)

fun("sakshi")
fun()

def country(name = "norway"):
    print("country = " ,name)

country()
country("new zeland")


def fun(animal,name):
    print("my animal is a " + animal)
    print("my ", animal + "name is " + name)

fun(animal = "dog",name= "tom") 

def fun(name,animal,nickname):
    print("my name is", name)
    print("I have a ",animal,"his name is ",nickname)

fun("aarya",animal ="dog",nickname = "tommy")

def fun(fruits):
    for fruit in fruits:
        print(fruit)

fruits = ["apple","banana","cheery","kiwi"]
fun(fruits)

def my_function(x, y):
  return x + y

result = my_function(5, 3)
print(result)

def my_function():
  return ["apple", "banana", "cherry"]

fruits = my_function()
print(fruits[0])
print(fruits[1])
print(fruits[2])


# local scope 

def fun():
    x = 10
    print(x)

fun()

def fun1():
    x = 100
    def fun2():
        print(x)
    fun2()

fun1()

# global scope

x = 100

def fun():
    print(x)

fun()
print(x)

x = 100

def fun():
    x = 200
    print(x)

fun()
print(x)