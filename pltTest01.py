import matplotlib.pyplot as plt
from fontTools.diff import color

plt.plot([1,2,3,4],[1,4,9,16], color="#FF6C6C", marker='D',
    linestyle="--") # 꺾은선 그래프
plt.fill_between([1,2,3,4][1:3], [1,4,9,16][1:3], color="#FF6C6C", alpha=0.3)
plt.xlabel('score') # x축 이름
plt.ylabel('students') # y축 이름
plt.axis([0, 5, 0, 20]) # 축 눈금의 범위
plt.show()
