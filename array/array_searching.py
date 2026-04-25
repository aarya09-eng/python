# Searching Arrays

'''
You can search an array for a certain value, and return the indexes that get a match.

To search an array, use the where() method.
'''

# example 1

import pandas as np

arr = np.array([1,2,3,4,7,3,4,8,1,4,2,6,3,8,4])

print(np.where(arr == 2))

# example 2

import pandas as np

arr = np.array([1,2,3,4,7,3,4,8,1,4,2,6,3,8,4])

print(np.where(arr%2 == 0))

# example 3

import pandas as np

arr = np.array([1,2,3,4,7,3,4,8,1,4,2,6,3,8,4])

print(np.where(arr%2 == 1))