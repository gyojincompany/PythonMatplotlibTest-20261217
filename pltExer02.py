import matplotlib.pyplot as plt
import numpy as np

x = np.random.normal(5, 3, 1000) # 평균 5, 표준편차가 3 인 정규분포 중 1000개의 값이 랜덤
y = np.random.normal(3, 2, 1000) # 평균 3, 표준편차가 2 인 정규분포 중 1000개의 값이 랜덤

plt.scatter(x,y, color='pink', alpha=0.5)
plt.title('2021 Math Score Distribution')
plt.xlabel('score')
plt.ylabel('student')
plt.legend(['math score'], loc='upper right')
plt.xlim(-5,15)
plt.ylim(-6,8)

plt.xticks(np.arange(-5,16,5))
plt.yticks(np.arange(-6,9,2))

plt.tight_layout()
plt.show()

