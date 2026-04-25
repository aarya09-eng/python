'''
    ARRAY INDEXING
'''


# 1D Array

import pandas as np

arr1 = np.array([1,2,3,4,5,6,7,8])

print(arr1[1])

# 2D Aarray

import pandas as np

arr2 = np.array([[1,2,3,4,5],[6,7,8,9,0]])

print(arr2[1,4])

#  3D Array

import pandas as np

arr3 = np.array([[[1,2,3,4,5],[6,7,8,9,10]],[[11,12,13,14,15],[16,17,18,19,20]],[[21,22,23,24,25],[16,27,28,29,30]]])

print(arr3[2,1,4])
print(arr3[2,0,3])


'''
    ARRAY NEGATIVE INDEXING
'''

# 1D Array

import pandas as np

arr1 = np.array([1,2,3,4,5,6,7,8])

print(arr1[-1])
print(arr1[-3:])


# 2D Aarray

import pandas as np

arr = np.array([[1,2,3,4],[5,6,7,8]])

print(arr[1,-3])

# 3D Array

import pandas as np

arr = np.array([[[1,2,3,4],[5,6,7,8]],[[1,2,3,4],[5,6,7,8]],[[1,2,3,4],[5,6,7,8]]])

print(type(arr))
print(arr.ndim)
print(arr[1,1,1])

'''
    CONCADENATION OF ARRAY
'''

# print sum of index of array

import pandas as np

arr = np.array([1,2,3,4,5,6,7,8,9])

print(arr[1]+arr[6])

# 2D Array

import pandas as np

arr1 = np.array([[1,2,3,4,5],[1,2,3,4,5]])

print(arr1[1,3]+arr1[0,3])

# print sum of two array

import pandas as np

arr1 = np.array([[1,2,3,4,5],[1,2,3,4,5]])
arr2 = np.array([[1,2,3,4,5],[1,2,3,4,5]])

arr3 = arr1+arr2

print(arr3)