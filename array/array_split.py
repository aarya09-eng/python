'''
    Splitting NumPy Arrays
'''

# Splitting is reverse operation of Joining.

# Joining merges multiple arrays into one and Splitting breaks one array into multiple.

# We use array_split() for splitting arrays, we pass it the array we want to split and the number of splits.

import pandas as np

arr = np.array([1,2,3,4,5,6,7,8,9])

new_arr = np.array_split(arr,5)

print(new_arr)
print(new_arr[0])
print(new_arr[2])

import pandas as np

arr = np.array([1, 2, 3, 4, 5, 6])

newarr = np.array_split(arr, 3)

print(newarr[0])
print(newarr[1])
print(newarr[2])


import pandas as np

arr = np.array([[1,2,3,4,5,6],[7,8,9,10,11,12],[3,4,6,3,6,5]])

new_arr = np.array_split(arr,5)

print(new_arr)


import pandas as np

arr = np.array([[1,2],[3,4],[5,6],[7,8],[9,10]])

new_arr = np.array_split(arr,3)

print(new_arr)

import pandas as np

arr = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12], [13, 14, 15], [16, 17, 18]])

newarr = np.hsplit(arr, 3)

print(newarr)