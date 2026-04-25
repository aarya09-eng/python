import matplotlib.pyplot as plt
import numpy as np

y = np.array([67,34,90,28])
mylabels = ["red","yellow","pink","white"]

plt.pie(y,labels= mylabels,startangle=90)
plt.show()

import matplotlib.pyplot as plt
import numpy as np

y = np.array([67,34,90,28])
mylabels = ["red","yellow","pink","white"]
myexplode = [0.2,0,0,0]

plt.pie(y,labels= mylabels,startangle=90,explode=myexplode)
plt.show()

import matplotlib.pyplot as plt
import numpy as np

y = np.array([67,34,90,28])
mylabels = ["red","yellow","pink","white"]

plt.pie(y,labels= mylabels,startangle=90)
plt.legend(title="colors",loc='lower left')
plt.show()