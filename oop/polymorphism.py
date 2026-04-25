# DUCK TYPING

class car:
    def __init__(self,brand,model):
        self.brand = brand 
        self.model = model 

    def move(self):
        print("Drive!")
        print("brand = ",self.brand)
        print("model = ",self.model)

class boat:
    def __init__(self,brand,model):
        self.brand = brand 
        self.model = model  

    def move(self):
        print("sail")
        print("brand =  ",self.brand)
        print("model = ",self.model)

class plane:
    def __init__(self,brand,model):
        self.brand = brand
        self.model = model 

    def move(self):
        print("fly")
        print("brand  = ",self.brand)
        print("model = ",self.model)

car1 = car("bmw","bmw 70x")
boat1 = boat("neward","new 123")
plane1 = plane("airindia","bolegan 123")

for x in (car1,boat1,plane1):
    x.move()

class dog:
    def speak(self):
        print("BOW!")

class cat:
    def speak(self):
        print("MEOW!")

class person:
    def speak(self):
        print("HELLO!")

def make_it_speak(anything):
    print(anything.speak())

dog = dog()
cat = cat()
person = person()

make_it_speak(dog)
make_it_speak(cat)
make_it_speak(person)


class animal:
    def speak(self):
        print("animal sound")

class dog(animal):
    def speak(self):
        print("Bow!")

class cat(animal):
    def speak(self):
        print("Meow")

dog = dog()
cat = cat()
animal = animal()

print(animal.speak())
print(dog.speak())
print(cat.speak())

# 

def add(a,b):
    return a+b

print(add(3,4))
print(add("hello"," word"))
print(add([2,3],[4,5]))

class bag:
    def __init__(self,items):
        self.items = items

    
class animal:
    def sound(self):
        print("some generic sound")

class dog(animal):
    def sound(self):
        print("Bark!")

class cat(animal):
    def sound(self):
        print("meow")

animals = [dog(),cat(),animal()]

for animal in animals:
    print(animal.sound())
