
import matplotlib.pyplot as plt 
import numpy as np

x = np.array([80,65,90,95,100,125,110,15,120,105])
y = np.array([24,250,260,235,280,29,300,310,39,330])

plt.scatter(x,y)
plt.show()



import matplotlib.pyplot as plt 
import numpy as np

x = np.array([25,36,15,94,36,48,75,95,15,88,35])
y = np.array([25,58,36,45,82,69,48,57,26,65,2])

plt.scatter(x,y)

x = np.array([80,65,56,48,36,78,69,26,45,36,58,15])
y = np.array([24,25,45,65,85,25,36,14,56,26,25,45])

plt.scatter(x,y)
plt.show()



import matplotlib.pyplot as plt 
import numpy as np

x = np.array([25,36,15,94,36,48,75,95,15,88,35])
y = np.array([25,58,36,45,82,69,48,57,26,65,2])

plt.scatter(x,y,color="blue")

x = np.array([80,65,56,48,36,78,69,26,45,36,58,15])
y = np.array([24,25,45,65,85,25,36,14,56,26,25,45])

plt.scatter(x,y,color="red")
plt.show()