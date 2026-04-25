'''
NumPy has some extra data types, and refer to data types with one character, like i for integers, u for unsigned integers etc.

Below is a list of all data types in NumPy and the characters used to represent them.

i - integer
b - boolean
u - unsigned integer
f - float
c - complex float
m - timedelta
M - datetime
O - object
S - string
U - unicode string
V - fixed chunk of memory for other type ( void )

'''

# checking datatype of an array(dtype)

import pandas as np

arr = np.array([1,2,3,4,5])

print(arr.dtype)   # it checks the datatype stored in the array

import pandas as np

arr = np.array(['aarya','banana','cheery'])

print(arr.dtype)

'''
    Creating Arrays With a Defined Data Type
'''

import pandas as np

arr = np.array([1,2,3,4,5],dtype = 'S')

print(arr)
print(arr.dtype)

import pandas as np

arr = np.array([1, 2, 3, 4], dtype='i4')

print(arr)
print(arr.dtype)


import pandas as np

arr = np.array([1.1, 2.1, 3.1])

newarr = arr.astype('i')

print(newarr)
print(newarr.dtype)


import pandas as np

arr = np.array([1, 0, 3])

newarr = arr.astype(bool)

print(newarr)
print(newarr.dtype)