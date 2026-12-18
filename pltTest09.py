import matplotlib.pyplot as plt
import numpy as np

arr = np.random.standard_normal((30,40))

plt.matshow(arr)
plt.colorbar(shrink=0.8, aspect=10)
plt.clim(-1.0, 1.0) # 색상의 범위 지정
plt.show()