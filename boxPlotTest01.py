import matplotlib.pyplot as plt

# 한글 깨짐 방지
plt.rcParams['font.family'] = "Malgun Gothic" # 맑은 고딕
plt.rcParams['axes.unicode_minus'] = False # 마이너스 기호 깨짐 방지

math_score = [25,60,70,75,80,85,90,95,100]
eng_score = [20,50,60,65,70,75,80,85,90]
sci_score = [10,65,70,75,80,85,90,95,100]

data = [math_score,eng_score,sci_score]

plt.figure(figsize=(10,5))

plt.boxplot(data,label=["수학","영어","과학"], showmeans=True)

plt.title("A반 학생 성적 분석")
plt.xlabel("과목")
plt.ylabel("점수")

plt.grid(axis="y", linestyle="--", alpha=0.3)
plt.show()