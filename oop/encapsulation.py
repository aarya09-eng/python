# public access specifier

class public:
    def __init__(self):
        self.name = "aarya"

    def display(self):
        print(self.name)

p = public()
p.display()
print(p.name)

class person:
    def __init__(self,name,age):
        self.name = name 
        self.age = age 

    def display(self):
        print(self.name)
        print(self.age)

p = person("aarya",23)
p.display()
        

# protected access

class protected:
    def __init__(self):
        self._name = "aarya"

class subclass(protected):
    def display(self):
        print(self._name)

p = subclass()
p.display()


class person:
    def __init__(self,name,age):
        self.name = name 
        self._age = age 

    def display(self):
        print(self.name)
        print(self._age)

p = person("aarya",23)
p.display()
        

# private access

class private:
    def __init__(self):
        self.__name = "aarya"
        
p = private()
print(p._private__name)


class person:
    def __init__(self,name,age):
        self.name = name 
        self.__age = age

    def display(self):
        print(self.name)
        print(self.__age)

p = person("aarya",32)
p.display()


