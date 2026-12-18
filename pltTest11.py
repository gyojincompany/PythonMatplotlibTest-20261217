import matplotlib.pyplot as plt

plt.style.use('Solarize_Light2')
plt.rcParams['figure.figsize']=(10,8)
plt.rcParams['font.size']=12

plt.plot([1,2,3],[4,5,6])

plt.savefig('test.png',dpi=50, facecolor='white', edgecolor='blue')

plt.show()

