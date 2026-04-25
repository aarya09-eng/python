from abc import ABC, abstractmethod

class vehicle(ABC):
    @abstractmethod  

    def drive(self):
        pass

class car(vehicle):
    def drive(self):
        print("i am driving an car")

class ship(vehicle):
    def drive(self):
        print("i am sailing an boat")

c = car()
s = ship()

c.drive()
s.drive()

from abc import ABC, abstractmethod

class animal(ABC):
    @abstractmethod

    def sound(self):
        print("i am an animal")

class dog(animal):
        print("BARK!")

d = dog()
d.sound()

from abc import ABC , abstractmethod

class animal(ABC):
    @property
    @abstractmethod
    def species(self):
        pass

class dog(animal):
    @property
    def species(self):
        return "canines"
    
d = dog()
print(d.species)

