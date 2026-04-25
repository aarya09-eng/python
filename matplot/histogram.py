import matplotlib.pyplot as plt
import numpy as np

x = np.random.normal(170,10,350)

plt.hist(x)
plt.show()

import matplotlib.pyplot as plt
import numpy as np

data = [12,14,13,17,18,20,22,15,16,19,21,18]

plt.hist(data,bins=6,edgecolor="black")
plt.title("data")
plt.xlabel("value")
plt.ylabel("frequency")
plt.show()
