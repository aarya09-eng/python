
import pandas as pd
import numpy as np

data =  pd.DataFrame(np.random.rand(6,3),index=['a','b','d','e','f','i'],columns=[1,2,3])

var = data.reindex(['a','b','c','d','e','f','h','i'])
print(var[2].isnull())