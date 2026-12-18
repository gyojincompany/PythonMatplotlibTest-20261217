import matplotlib.pyplot as plt
import numpy as np

# score=[68,81,64,56,78,74,61,77,66,90,95,66,68,59,
#     71,80,81,74,70,65,99,55,43,22]


a = 2.0 * np.random.randn(10000) + 1.0
# randn->정규분포->2를 곱함->표준편차 2, +1.0 중심 1
b = np.random.standard_normal(10000)
# 표준정규분포 10000개 추출 N(0, 1)
c = 20.0 * np.random.randn(5000) - 10.0
# 정규분포에서 5000개 추출, -10 평균이 -10, 표준편차 20

plt.hist(a, bins=100, density=True, alpha=0.7, histtype='step', label='a')
plt.hist(b, bins=50, density=True, alpha=0.5, histtype='stepfilled', label='b')
plt.hist(c, bins=100, density=True, alpha=0.9, histtype='step', label='c')

plt.legend()

plt.show()