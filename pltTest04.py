import matplotlib.pyplot as plt
import numpy as np


# 한글 깨짐 방지
plt.rcParams['font.family'] = "Malgun Gothic" # 맑은 고딕
plt.rcParams['axes.unicode_minus'] = False # 마이너스 기호 깨짐 방지

x = np.arange(3) # 0 1 2

years = ['2024년','2025년','2026년']
values = [100,400,900]

plt.bar(x, values, width=0.5,
    color="springgreen", edgecolor="gray", linewidth=3) # bar()->막대그래프
plt.xticks(x, years)
plt.show()

