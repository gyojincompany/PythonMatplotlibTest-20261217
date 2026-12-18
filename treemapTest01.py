import matplotlib.pyplot as plt
import squarify

# 한글 깨짐 방지
plt.rcParams['font.family'] = "Malgun Gothic" # 맑은 고딕
plt.rcParams['axes.unicode_minus'] = False # 마이너스 기호 깨짐 방지

subject = ["수학","영어","과학","국어"]
hours = [40,30,20,10]

squarify.plot(
    sizes=hours,
    label=subject,
    color=["red","green","blue","yellow"],
    alpha=0.8
)

plt.title("과목 공부 시간")
plt.axis("off") # 좌표축 숨기기
plt.show()
