# NumPy is a Python library used for working with arrays.

# It also has functions for working in domain of linear algebra, fourier transform, and matrices.


'''
    CREATING AN ARRAY
'''


import pandas as np

# 1-D Array

arr = np.array([1,2,3,4,5,6])
print(arr)

# 2-D Array

import pandas as np

arr = np.array([[1,2,3,4,5]])
print(arr)
print(type(arr))   # printd the type of array
print(arr.ndim)  # printd the dimensions of the array

# 3-D Array

import pandas as np

arr = np.array([[[1,2,3],[4,5,6]],[[1,2,3],[1,2,3]],[[1,2,3],[1,2,3]]])

print(type(arr))
print(arr.ndim)

# N-D array 

import pandas as np

arr = np.array([1,2,3,4,5,6],ndmin=23)

print(arr)
print(type(arr))
print("the dimensions of array = ",arr.ndim)

# Different types of array 

import pandas as np

a = np.array(32)
b = np.array([1,2,3,4])
c = np.array([[1,2,3,4],[1,2,3,4]])
d = np.array([[[1,2,3,4],[1,2,3,4]],[[1,2,3,4],[1,2,3,4]]])
e = np.array([1,2,3,4,5],ndmin=34)

print(a.ndim)
print(b.ndim)
print(c.ndim)
print(d.ndim)
print(e.ndim)
