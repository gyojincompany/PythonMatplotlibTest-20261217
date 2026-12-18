import matplotlib.pyplot as plt

data2015 = [500,450,520,610]
data2016 = [690,700,820,900]
data2017 = [1100,1030,1200,1380]
data2018 = [1500,1650,1700,1850]
data2019 = [1990,2020,2300,2420]
data2020 = [1020,1600,2200,2550]

quarters = ['First','Second','Third','Fourth']

plt.plot(quarters, data2015, label='2015')
plt.plot(quarters, data2016, label='2016')
plt.plot(quarters, data2017, label='2017')
plt.plot(quarters, data2018, label='2018')
plt.plot(quarters, data2019, label='2019')
plt.plot(quarters, data2020, label='2020')

plt.title("2015~2020 Quearterly sales")
plt.xlabel("Quarter")
plt.ylabel("Sales")
plt.legend()
plt.show()