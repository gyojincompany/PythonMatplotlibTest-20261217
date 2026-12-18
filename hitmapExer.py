import matplotlib.pyplot as plt
import numpy as np

# 한글 깨짐 방지
plt.rcParams['font.family'] = "Malgun Gothic" # 맑은 고딕
plt.rcParams['axes.unicode_minus'] = False # 마이너스 기호 깨짐 방지

scores= [
            [90,85,95],
            [80,75,60],
            [70,65,80],
            [60,90,70]
        ]

plt.matshow(scores, cmap=plt.cm.Blues)

plt.xticks([0,1,2],['국어','영어','수학'])
plt.yticks([0,1,2,3],labels=["길동","순신","유신","감찬"])

plt.colorbar(shrink=0.8)
plt.show()
