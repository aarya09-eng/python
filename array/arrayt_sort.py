'''
Sorting means putting elements in an ordered sequence.

Ordered sequence is any sequence that has an order corresponding to elements, like numeric or alphabetical, ascending or descending.

The NumPy ndarray object has a function called sort(), that will sort a specified array.

'''

# sorting array of numbers 

import pandas as np

arr = np.array([45,24,75,32,45,22,52])

print(np.sort(arr))

# sorting array in decending order

import pandas as np

arr = np.array([45,35,6,44,34,5,24,59])

print(np.sort(arr)[::-1])

# sorting array of  characters 

import pandas as np

arr = np.array(['d','r','w','b','g','f','o'])

print(np.sort(arr))

# in decending order

import pandas as np

arr = np.array(['d','r','w','b','g','f','o'])

print(np.sort(arr)[::-1])

# sorting array of strings

import pandas as np

arr = np.array(["once","upon","a","time","there","was","a","girl"])

print(np.sort(arr))

# sorting an 2D array

import pandas as np

arr = np.array([[34,24,654,33],[34,63,54,24]])

print(np.sort(arr))

# sorting an boolean array

import pandas as np

arr = np.array([False,True,True,False,True])

print(np.sort(arr))


 