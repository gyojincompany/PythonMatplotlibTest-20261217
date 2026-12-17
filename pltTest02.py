import matplotlib.pyplot as plt
import numpy as np
from PIL.ImageOps import pad

a = np.arange(0,2,0.2)
# [0. 0.2 0.4 0.6 0.8 1. 1.2 1.4 1.6 1.8]
# plt.plot(a, a, 'r--', a, a**2, 'bo', a, a**3, 'g-.')
plt.plot(a, a, 'bo')
plt.plot(a, a**2, color='#e35f62', marker='*', linewidth=2)
plt.plot(a, a**3, color='springgreen', marker='^', markersize=9)
plt.grid(True, axis='y', alpha=0.3, color="red", linestyle="--") # 그래프 배경에 격자(그리드) 설정하기
plt.xticks([1,2,3,4,5,6],labels=['Jan','Feb','Mar','Apr','May','Jun'])
plt.yticks([0,1,2,3,4,5],('1won','2won','3won','4won','5won','6won'))
plt.tick_params(axis='x', direction='in', length=10, pad=15, labelsize=12
, width=2, color='red')

plt.show()
