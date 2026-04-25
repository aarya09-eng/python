'''
Pandas is a Python library used for working with data sets.

It has functions for analyzing, cleaning, exploring, and manipulating data.

The name "Pandas" has a reference to both "Panel Data", and "Python Data Analysis" and was created by Wes McKinney in 2008.

'''

import pandas as pd

a = [4, 5 , 2, 6, 7]

var = pd.Series(a)
print(var)

import pandas as pd

a = [4, 5 , 2, 6, 7]

var = pd.Series(a, index=[1,2,3,4,5])
print(var)

import pandas as pd 

a = [23, 45, 32, 56, 77, 45]
index_values = [1, 2, 3, 4, 5, 6]

var = pd.Series(a,index=index_values )
print(var)

import pandas as pd 

calories = {
    'day1' : 123,
    'day2' : 324,
    'day3' : 59,
}

var = pd.Series(calories)
print(var)

import pandas as pd 

calories = {
    'day1' : [1,2,3,4],
    'day2' : [5,6,7,8],
    'day3' : [9,10,11,12],
}

var = pd.Series(calories)
print(var)
print(var["day1"])

import pandas as pd 

calories = {
    'day1' : 254,
    'day2' : 358,
    'day3' : 486,
}

var = pd.Series(calories, index = ["day1","day2","day3"])
print(var)
print(var["day2"])


import pandas as pd

a = [4, 5 , 2, 6, 7]

var = pd.DataFrame(a, index=[1,2,3,4,5])
print(var)

import pandas as pd 

car = {
    'brand' : ["BMW","Mercedes","Buggati"],
    "year"  : [1923,1987,1965]
}

var = pd.DataFrame(car)
print(var)

import pandas as pd 

data = {
    "calories" : [12,34,53,56],
    "days" : [1,2,3,4], 
}

var = pd.DataFrame(data, index = ['a','b','c','d'])
print(var)

import pandas as pd 

data = {
    "calories" : [12,34,53,56],
    "days" : [1,2,3,4], 
}

var = pd.DataFrame(data)
print(var.loc[2])

import pandas as pd 

data = {
    "calories" : [12,34,53,56],
    "days" : [1,2,3,4], 
}

var = pd.DataFrame(data)
print(var.loc[[0,2]])

import pandas as pd

a = [1,2,3,4]
b = [5,6,7,8]
c = [9,10,11,12]

data = [a,b,c]

var = pd.DataFrame(data,columns=['n1','n2','n3','n4'])
print(var)

# Read CSV Files

import pandas as pd 

var = pd.read_csv("sample.csv")
print(var.to_string())

import pandas as pd 

var = pd.read_csv("sample.csv")
print(var)

import pandas as pd

pd.options.display.max_rows = 9999

df = pd.read_csv("sample.csv")

print(df) 

import pandas as pd

data = {
    "Name": ["Aarya", "Rahul", "Sneha", "Kiran", "Meena"],
    "Age": [21, 22, 20, 23, 21],
    "Marks": [85, 90, 78, 88, 92],
    "City": ["Pune", "Mumbai", "Delhi", "Chennai", "Pune"]
}

var = pd.DataFrame(data)
print(var.head(2))
print(var.columns)
print(var.shape)
print(var.describe)
print(var.info)

import pandas as pd

a = [1,2,3,4]
b = [5,6,7,8]
c = [9,10,11,12]

data = [a,b,c]

var = pd.DataFrame(data)
print(var.tail(2))


# REINDEX 

import pandas as pd
import numpy as np


data = pd.DataFrame(np.random.rand(5,3), index=['a','c','d','f','h'], columns=[1,2,3])

var = data.reindex(['a','b','c','d','e','f','h'])
print(var)

# Removing Rows

import pandas as pd
import numpy as np

data =  pd.DataFrame(np.random.rand(6,3),index=['a','b','d','e','f','i'],columns=[1,2,3])

var = data.reindex(['a','b','c','d','e','f','h','i'])
print(var.isnull())


import pandas as pd
import numpy as np

data =  pd.DataFrame(np.random.rand(6,3),index=['a','b','d','e','f','i'],columns=[1,2,3])

var = data.reindex(['a','b','c','d','e','f','h','i'])
print(var[2].isnull())


import pandas as pd
import numpy as np

data =  pd.DataFrame(np.random.rand(6,3),index=['a','b','d','e','f','i'],columns=[1,2,3])

var = data.reindex(['a','b','c','d','e','f','h','i'])
print(var[2].notnull())


import pandas as pd 
import numpy as np 

data = pd.DataFrame(np.random.rand(4,3),index=['a','c','e','g'],columns=[1,2,3])

var = data.reindex(['a','b','c','d','e','f','g'])
print(var)
print(var.dropna())


import pandas as pd 

data = pd.DataFrame({'one':[10,20,30,40,50],'two':[60,70,80,90,100]})

print(data)
print(data.replace({20:100,70:20}))


import pandas as pd 
import numpy as np

data = pd.DataFrame(np.random.rand(4,3),index=['a','c','e','g'],columns=[1,2,3])

var = data.reindex(['a','b','c','d','e','f','g'])
print(var)
print(var.bfill())


import pandas as pd 
import numpy as np

data = pd.DataFrame(np.random.rand(4,3),index=['a','c','e','g'],columns=[1,2,3])

var = data.reindex(['a','b','c','d','e','f','g'])
print(var)
print(var.ffill())