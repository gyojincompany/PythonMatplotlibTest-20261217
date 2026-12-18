import matplotlib.pyplot as plt
import numpy as np

x = np.random.rand(30)
y = np.random.rand(30)

colors = np.random.rand(30)

shape = np.pi * (np.random.rand(30) * 20) **2 # 점의 면적

plt.scatter(x,y, s=shape, c=colors, alpha=0.7, marker='*')
plt.text(0.5, 0.3, "Scatter Test")
plt.show()