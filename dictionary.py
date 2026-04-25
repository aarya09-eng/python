'''
Dictionaries are used to store data values in key:value pairs.

A dictionary is a collection which is ordered*, changeable and do not allow duplicates.

As of Python version 3.7, dictionaries are ordered. In Python 3.6 and earlier, dictionaries are unordered.

Dictionaries are written with curly brackets, and have keys and values:

thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
'''

thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}

print(thisdict)
print(type(thisdict))

thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}

print(thisdict["brand"])
print(thisdict["year"])

# Accessing Items

thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}

x = thisdict.get("model")
y = thisdict.get("year")

print(x,y)


thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}

x = thisdict.keys()
y = thisdict.values()
print(x)
print(y)

# changing and adding new items 

thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}

print(thisdict)
thisdict["color"] = "red"
print(thisdict)

thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}

print(thisdict)
thisdict["year"] = 1900
print(thisdict)

thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}

print(thisdict)
thisdict.update({"brand" : "BMW"})
print(thisdict)

# Remove Dictionary Items

thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}

thisdict.pop("model")
print(thisdict)

thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}

del thisdict["model"]
print(thisdict)

thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}

thisdict.clear()
print(thisdict)

# checking if key exist

thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}

if "year" in thisdict:
    print("exist")
else:
    print("not exist")

thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}

print("model" in thisdict)
print("apple" in thisdict)
print("model" not in thisdict)
print("apple" not in thisdict)

# looping in dictoiners

thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}

for i in thisdict:
    print(i)

thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}

for i in thisdict:
    print(thisdict[i])

thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}

for i in thisdict.keys():
    print(i)

thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}

for i in thisdict.values():
    print(i)

thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}

for i in thisdict.items():
    print(i)

thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}

for i,j in thisdict.items():
    print(i,j)

# cpoying a dictionery

thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}

mydict = thisdict.copy()
print(mydict)


thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}

mydict = dict(thisdict)
print(mydict)

# nested dictionery

child = {
    "child1" : {
    "name" : "emily",
    "age"  : 23
    },

    "child2" : {
    "name" : "emma",
    "age" : 20
    },

    "child3" : {
    "name" : "ada",
    "age" : 26
    },
}

print(child)
print(child["child2"]["age"])


child1 = {
  "name" : "Emil",
  "year" : 2004
}
child2 = {
  "name" : "Tobias",
  "year" : 2007
}
child3 = {
  "name" : "Linus",
  "year" : 2011
}

family = {
    "child1" : child1,
    "child2" : child2,
    "child3" : child3
}

print(family)

myfamily = {
    "child1" : {
    "name" : "emily",
    "age"  : 23
    },

    "child2" : {
    "name" : "emma",
    "age" : 20
    },

    "child3" : {
    "name" : "ada",
    "age" : 26
    },
}

for x, obj in myfamily.items():
  print(x)

  for y in obj:
    print(y + ':', obj[y])


'''
clear()	Removes all the elements from the dictionary
copy()	Returns a copy of the dictionary
fromkeys()	Returns a dictionary with the specified keys and value
get()	Returns the value of the specified key
items()	Returns a list containing a tuple for each key value pair
keys()	Returns a list containing the dictionary's keys
pop()	Removes the element with the specified key
popitem()	Removes the last inserted key-value pair
setdefault()	Returns the value of the specified key. If the key does not exist: insert the key, with the specified value
update()	Updates the dictionary with the specified key-value pairs
values()	Returns a list of all the values in the dictionary
'''