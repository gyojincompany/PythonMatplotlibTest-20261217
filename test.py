import matplotlib.pyplot as plt

# 1. 데이터 설정
ratio = [34, 12, 16, 18]
labels = ["Apple", "Banana", "Orange", "Grape"]

# 2. 그래픽 디자인 스타일 설정
# Apple(첫 번째 항목)만 살짝 분리(explode)하고 선명한 컬러로 강조, 나머지는 차분한 톤으로 구성
explode = (0.12, 0.02, 0.02, 0.02)
colors = ["#FF4D4F", "#E6E8EC", "#DCE1E7", "#CFD5DD"]
edge_color = "#FFFFFF"

# 한글 폰트 설정 (환경에 맞게 조정 가능)
plt.rcParams["font.sans-serif"] = ["Malgun Gothic", "AppleGothic", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

fig, ax = plt.subplots(figsize=(8, 6), dpi=150)
fig.patch.set_facecolor("#FAFBFD")
ax.set_facecolor("#FAFBFD")

# 3. 파이 차트 생성
wedges, texts, autotexts = ax.pie(
    ratio,
    labels=labels,
    explode=explode,
    colors=colors,
    autopct=lambda pct: f"{pct:.1f}%\n({int(round(pct * sum(ratio) / 100.0))})",
    startangle=140,
    counterclock=False,
    pctdistance=0.68,
    labeldistance=1.12,
    shadow=True,
    wedgeprops={
        "linewidth": 2.2,
        "edgecolor": edge_color,
        "antialiased": True,
    },
    textprops={
        "fontsize": 11,
        "color": "#374151",
    },
)

# 4. 'Apple' 라벨 및 수치 텍스트 강조
texts[0].set_fontsize(13)
texts[0].set_fontweight("bold")
texts[0].set_color("#B91C1C")

for i, autotext in enumerate(autotexts):
    if i == 0:
        autotext.set_fontsize(11)
        autotext.set_fontweight("bold")
        autotext.set_color("#FFFFFF")
    else:
        autotext.set_fontsize(9.5)
        autotext.set_color("#4B5563")

# 5. 제목 및 부제 추가
plt.suptitle(
    "Fruit Share — Highlighting Apple",
    x=0.5,
    y=0.95,
    fontsize=16,
    fontweight="bold",
    color="#111827",
)
ax.set_title(
    "Apple leads with 34 out of 80 total units",
    fontsize=10.5,
    color="#6B7280",
    pad=16,
)

ax.axis("equal")  # 완벽한 원형 유지
plt.tight_layout(rect=[0, 0, 1, 0.91])

# 파일 저장 및 화면 출력
plt.savefig("apple_highlighted_pie.png", dpi=150, facecolor=fig.get_facecolor())
plt.show()
