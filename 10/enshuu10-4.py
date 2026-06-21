import numpy as np
import matplotlib.pyplot as plt

def animal(n,m,k):
    day_list=np.arange(100)
    y=[]
    for i in range(day_list):

        A=np.dot([[-4/100,4/100,0],[-6/100,3/100,3/100],[0,-1/100,1/100]],[[n-1000],[m-3000],[k]])
        A+=([n],[m],[k])
        n=A[0]
        m=A[1]
        k=A[2]
        y.append([A[0],A[1],A[2]])
    plt.