'''
    Array sllicing 

Slicing in python means taking elements from one given index to another given index.

We pass slice instead of index like this: [start:end].

We can also define the step, like this: [start:end:step].

If we don't pass start its considered 0

If we don't pass end its considered length of array in that dimension

If we don't pass step its considered 1

'''

# 1D Array

import pandas as np

arr = np.array([1,2,3,4,5,6,7,8,9])

print(arr[1:])
print(arr[:6])
print(arr[::2])
print(arr[2:7])
print(arr[:6:1])
print(arr[::-1])
print(arr[-1:-5:-1])

# 2D Array

import pandas as np

arr = np.array([[1,2,3,4],[5,6,7,8],[9,10,11,12]])

print(arr[0,:])
print(arr[:,0])
print(arr[1:2,:])
print(arr[0:2,1:3])

# 3D Array

import pandas as np

arr = np.array([[[1,2,3],[4,5,6]],[[7,8,9],[10,11,12]],[[13,14,15],[16,17,18]]])

print(arr[1:2,1:2,1:3])
print(arr[2,:,:])