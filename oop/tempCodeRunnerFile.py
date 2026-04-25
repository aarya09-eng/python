
class person:
    def __init__(self,name,age):
        self.name = name 
        self._age = age 

    def display(self):
        print(self.name)
        print(self._age)

p = person("aarya",23)
p.display()
        