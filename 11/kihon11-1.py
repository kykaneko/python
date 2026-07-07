import random
import matplotlib.pyplot as plt

t=0
X=[]
Y=[]
for i in range(1000):
    x=random.random()
    y=random.random()
    if(x**2+y**2<1):
        t+=1
    X.append(x)
    Y.append(y)
print(t/1000)
plt.scatter(X,Y)
plt.show()
