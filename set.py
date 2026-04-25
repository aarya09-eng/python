'''
Sets are used to store multiple items in a single variable.

Set is one of 4 built-in data types in Python used to store collections of data, the other 3 are List, Tuple, and Dictionary, all with different qualities and usage.

A set is a collection which is unordered, unchangeable*, and unindexed.
'''

set = {"apple","cheery","banana","kiwi","orange","melon"}

print(set)
print(type(set))
print(len(set))

# accesing items in set

set = {"apple","cheery","banana","kiwi","orange","melon"}

for x in set:
    print(x)

set = {"apple","cheery","banana","kiwi","orange","melon"}

print("banana" in set)
print("car" in set)
print("banana" not in set)
print("car" not in set)

# adding items to set

set = {"apple","cheery","banana","kiwi","orange","melon"}

set.add("new")
print(set)

name = {"aarya","sakshi","rutuja","shrusti","devika"}
place = {"jaipur","delhi","mumbai","pune"}

name.update(place)
print(name)


thisset = {"apple", "banana", "cherry"}
mylist = ["kiwi", "orange"]

thisset.update(mylist)

print(thisset)

# remove set items

set = {"apple","cheery","banana","kiwi","orange","melon"}

set.remove("cheery")
print(set)

set = {"apple","cheery","banana","kiwi","orange","melon"}

set.discard("apple")
print(set)

set = {"apple","cheery","banana","kiwi","orange","melon"}

x = set.pop()
print(x)
print(set)

# looping in sets

set = {"apple","cheery","banana","kiwi","orange","melon"}

for i in set:
    print(i)

# join sets in sets

'''
    union( | )
'''

set = {"apple","cheery","banana","kiwi","orange","melon"}
set1 = {"a", "b", "c"}
set2 = {1, 2, 3}

set1 = set1.union(set2)
print(set1)

set = set.union(set1,set2)
print(set)

set = {"apple","cheery","banana","kiwi","orange","melon"}
set1 = {"a", "b", "c"}
set2 = {1, 2, 3}

set3 = set1 | set2
print(set3)

set4 = set1 | set2 | set
print(set4)

set1 = {"a", "b", "c"}          # joining set and tuple
set2 = (1, 2, 3)

set = set1.union(set2)
print(set)


'''
    intersection( & )
'''

set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}

set = set1.intersection(set2)
print(set)

set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}

set = set1 & set2
print(set)

set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}

set1.intersection_update(set2)
print(set1)

set1 = {"apple", 1,  "banana", 0, "cherry"}
set2 = {False, "google", 1, "apple", 2, True}

set3 = set1.intersection(set2)

print(set3)

'''
    diffrences( - )
'''

set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}

set3 = set1.difference(set2)
print(set3)

set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}

set3 = set1 - set2
print(set3)

set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}

set1.difference_update(set2)

print(set1)

'''
    Symmetric diffrences( ^ )
'''

set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}

set3 = set1.symmetric_difference(set2)
print(set3)

set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}

set3 = set1 ^ set2
print(set3)

set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}

set1.symmetric_difference_update(set2)

print(set1)

'''
add()	 	Adds an element to the set
clear()	 	Removes all the elements from the set
copy()	 	Returns a copy of the set
difference()	-	Returns a set containing the difference between two or more sets
difference_update()	-=	Removes the items in this set that are also included in another, specified set
discard()	 	Remove the specified item
intersection()	&	Returns a set, that is the intersection of two other sets
intersection_update()	&=	Removes the items in this set that are not present in other, specified set(s)
isdisjoint()	 	Returns whether two sets have a intersection or not
issubset()	<=	Returns True if all items of this set is present in another set
 	<	Returns True if all items of this set is present in another, larger set
issuperset()	>=	Returns True if all items of another set is present in this set
 	>	Returns True if all items of another, smaller set is present in this set
pop()	 	Removes an element from the set
remove()	 	Removes the specified element
symmetric_difference()	^	Returns a set with the symmetric differences of two sets
symmetric_difference_update()	^=	Inserts the symmetric differences from this set and another
union()	|	Return a set containing the union of sets
update()	|=	Update the set with the union of this set and others

'''