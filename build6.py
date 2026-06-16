import numpy as np
marks=np.array([45,67,89,32,76,50])
print(np.mean(marks))
print(np.median(marks))
print(np.std(marks))
print(marks>60)

import matplotlib.pyplot as plt
Subjects = ["maths", "English", "Science", "Kiswahili", "ICT"]
Students =[12,8,10,6,4]
percentage=[30,20,25,15,10]
plt.pie(percentage, labels=Subjects,  autopct="%1.1f%%")
plt.title("distribution of favorite subjects")
plt.show()

Days=["Monday","Tuesday","Wednesday","Thursday","Friday"]
Sales_per_day=[1200,1500,1800,1400,2000]

plt.bar(Days, Sales_per_day) #create the bar chat
plt.title("Weekly Sales Performance")
plt.show()
