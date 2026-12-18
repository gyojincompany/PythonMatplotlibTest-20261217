import matplotlib.pyplot as plt

# 한글 깨짐 방지
plt.rcParams['font.family'] = "Malgun Gothic" # 맑은 고딕
plt.rcParams['axes.unicode_minus'] = False # 마이너스 기호 깨짐 방지

days = ["월","화","수","목","금","토","일"]
temper = [10,11,8,3,0,9,10] # 요일별 온도
temper2 = [3,8,5,1,0,4,3] # 작년 기온

plt.plot(days, temper, color="red", marker="o", linestyle="--",
    markersize=10, linewidth=2, label="2026년 온도" ) # label:범례 이름
plt.plot(days, temper2, color="green", marker="o", linestyle="--",
    markersize=10, linewidth=2, label="2025년 온도" ) # label:범례 이름

title_font = {
    "fontsize" : 20,
    "fontweight" : "bold",
    "color" : "blue"
}

plt.title("주간 온도 변화", loc='center', pad=20,
    fontdict=title_font) # 그래프 제목
plt.xlabel("요일")
plt.ylabel("온도")

plt.grid(True, axis='y', alpha=0.3, color="blue", linestyle="-")
plt.legend() # 범례 출력

plt.show()



