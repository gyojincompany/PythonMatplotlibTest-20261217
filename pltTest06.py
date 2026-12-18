import matplotlib.pyplot as plt
import numpy as np

np.random.seed(0)

N = 50
x = np.random.rand(N) # 0~1사이 범위 랜덤수 50개
y = np.random.rand(N) # 0~1사이 범위 랜덤수 50개
colors = np.random.rand(N) # 점의 색
area = (30 * np.random.rand(N))**2

plt.scatter(x,y, c=colors,alpha=0.5, marker='D', s=100)


plt.show()




