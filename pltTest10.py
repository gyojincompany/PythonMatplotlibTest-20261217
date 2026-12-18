import matplotlib.pyplot as plt

plt.subplot(2,2,1) # 2행 2열 그래프 공간 중에서 1번째 공간에 그래프 생성
plt.plot([1,2,3],[4,5,6])
plt.title("first graph")

plt.subplot(2,2,2) # 2행 2열 공간에 2번째 공간
plt.bar(["A","B","c"],[10,20,30])
plt.title("second graph")

plt.subplot(2,2,3)
plt.scatter([1,2,3],[10,20,30])
plt.title("third graph")

plt.subplot(2,2,4)
plt.pie([1,2,3],labels=["A","B","C"])
plt.title("fourth graph")

plt.tight_layout() # 그래프들이 겹치지 않도록 자동 여백 지정

plt.show()