import matplotlib.pyplot as plt
import numpy as np

marks=[90,50,40,60,55,44,30,10,35,84]
# grade_intervals = [0,35,50,60,70,80,90,100]
bins=30

plt.title('Student Grade Analysis')
plt.hist(marks,grade_intervals,histtype='bar',rwidth=0.7,facecolor='g')
plt.xticks(grade_intervals)
plt.xlabel('Distribution of students')
plt.ylabel('Count of students')
plt.show()

plt.title('Student Grade Analysis')
plt.hist(marks,grade_intervals,histtype='stepfilled',rwidth=0.7,facecolor='g')
plt.xticks(grade_intervals)
plt.xlabel('Distribution of students')
plt.ylabel('Count of students')
plt.show()

student_count=[15,25,12,8]
student_performance=['Excellent','Good','Average','Poor']
plt.figure(figsize=(8,10))
plt.pie(student_count,labels=student_performance,startangle=0,explode=[0.2,0,0,0],
        shadow=True,colors=['r','b','g','y'],autopct='%2.1f%%')
plt.legend(title='Performances')
plt.show()

City=['Mumbai','Banglore','Chennai','Kolkata']
Population=[10,20,30,40]
c_lst=['red','blue','green','yellow']
plt.bar(City,Population,color=c_lst,width=0.5)
plt.xlabel('City Name')
plt.ylabel('Population in lakhs')
plt.title('City Population Analysis')
plt.show()

Population=[10,20,30,40]
c_lst=['red','blue','green','yellow']
plt.barh(City,Population,color=c_lst,height=0.5)
plt.xlabel('City Name')
plt.ylabel('Population in lakhs')
plt.title('City Population Analysis')
plt.show()

x = np.array([5,7,8,7,2,17,2,9,4,11,12,9,6])
y = np.array([99,86,87,88,111,86,103,87,94,78,77,85,86])
plt.scatter(x,y)

x = np.array([2,2,8,1,15,8,12,9,7,3,11,4,7,14,12])
y = np.array([100,105,84,105,90,99,90,95,94,100,79,112,91,80,85])
plt.scatter(x,y)

plt.show()

ypoints = np.array([3,8,1,10])
plt.plot(ypoints, linestyle = 'dotted',marker = '*')
plt.show()