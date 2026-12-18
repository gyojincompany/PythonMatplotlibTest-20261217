import matplotlib.pyplot as plt

ratio = [34,12,16,18]
labels = ['Apple','Banana','Orange','Grape']

plt.pie(ratio, labels=labels, autopct='%.1f%%',
    startangle=260, explode=(0.1,0.05,0.05,0.05), shadow=True,
    colors=['blue','yellow','orange','violet'],
    wedgeprops={'edgecolor':'red','linewidth':3})
plt.show()