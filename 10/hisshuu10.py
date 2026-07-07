import copy

titles=["出席番号","英語","微積","線形代数","プログラミング"]


data=[[1, 86, 10, 58, 62], [2, 63, 70, 85, 84], [3, 81, 96, 94, 93], [4, 86, 47, 100, 75], [5, 72, 13, 53, 63], [6, 69, 85, 100, 89], [7, 89, 53, 74, 77], [8, 97, 46, 75, 75], [9, 59, 47,
100, 75], [10, 76, 85, 86, 89], [11, 84, 47, 88, 75], [12, 78, 27, 73, 68], [13, 87, 77, 95, 86], [14, 81, 66, 65, 82], [15, 86, 68, 76, 83], [16, 86, 57, 68, 79], [17, 73, 46, 66,
75], [18, 93, 38, 80, 72], [19, 67, 35, 83, 71], [20, 72, 100, 63, 100], [21, 75, 100, 100, 100], [22, 73, 53, 100, 77], [23, 67, 100, 28, 99], [24, 66, 9, 70, 61], [25, 97, 79,
88, 87], [26, 50, 52, 68, 77], [27, 89, 22, 73, 66], [28, 67, 41, 97, 73], [29, 78, 78, 91, 87], [30, 96, 64, 67, 82], [31, 74, 81, 54, 88], [32, 67, 42, 75, 73], [33, 78, 84, 75,
89], [34, 100, 12, 74, 62], [35, 79, 48, 81, 75], [36, 65, 51, 70, 77], [37, 97, 43, 93, 74], [38, 65, 90, 99, 91], [39, 72, 8, 74, 61], [40, 83, 58, 99, 79], [41, 79, 100, 65, 97],
[42, 86, 94, 97, 93], [43, 88, 59, 53, 80], [44, 100, 30, 54, 69], [45, 69, 61, 66, 80], [46, 68, 0, 100, 57], [47, 84, 70, 87, 84], [48, 71, 51, 80, 77], [49, 94, 100, 100, 100],
[50, 82, 12, 51, 62], [51, 70, 0, 76, 57], [52, 76, 87, 62, 90], [53, 68, 84, 70, 89], [54, 89, 51, 93, 77], [55, 76, 93, 80, 92], [56, 72, 66, 91, 82], [57, 69, 37, 86, 71], [58,
88, 37, 70, 72], [59, 99, 1, 89, 58], [60, 69, 53, 86, 78], [61, 88, 49, 94, 76], [62, 94, 58, 81, 79], [63, 65, 83, 78, 89], [64, 75, 82, 100, 88], [65, 74, 38, 74, 72], [66, 68,
74, 84, 85], [67, 85, 79, 63, 87], [68, 76, 45, 70, 74], [69, 79, 39, 78, 72], [70, 86, 44, 71, 74], [71, 65, 92, 84, 92], [72, 76, 9, 100, 61], [73, 74, 38, 100, 72], [74, 61, 77,
66, 86], [75, 84, 61, 51, 80], [76, 80, 65, 100, 82], [77, 100, 77, 74, 86], [78, 86, 87, 100, 90], [79, 71, 83, 90, 89], [80, 78, 46, 58, 75], [81, 93, 86, 80, 90], [82, 53, 29,
68, 69], [83, 78, 92, 94, 92], [84, 63, 65, 83, 82], [85, 69, 19, 100, 65], [86, 81, 58, 96, 79], [87, 96, 19, 66, 65], [88, 91, 96, 99, 93], [89, 100, 48, 89, 76], [90, 69, 66,
73, 82], [91, 100, 62, 66, 81], [92, 55, 58, 75, 79], [93, 73, 98, 84, 94], [94, 93, 57, 86, 79], [95, 98, 69, 70, 83], [96, 96, 60, 84, 80], [97, 89, 57, 50, 79], [98, 80, 71, 87,
84], [99, 62, 32, 100, 69], [100, 79, 85, 77, 89]]

def lisum(n,j):
    m=0
    for i in range(len(n)):
        if(n[i][j]<60):
            m+=1
    return m

def biseki(n,j):
    a=copy.deepcopy(n)
    for i in range(len(n)):
        a[i][j]=n[i][j]*3//5+40
        print(f"出席番号{i+1}:{a[i][j]}")
    return a

def min(n,j):
    m=0
    for i in range(len(n)):
        m+=n[i][j]
    return m/len(n)
        
def V(n,j):
    m=min(n,j)**2
    k=0
    for i in range(len(n)):
        k+=n[i][j]**2
    k/=len(n)
    return k-m

def C(n,j,k):
    m=0
    for i in range(len(n)):
        m+=n[i][j]*n[i][k]
    m/=len(n)
    return m-min(n,j)*min(n,k)

a=(biseki(data,2))
sum_list=[]
for i in range(len(data)):
    k=0
    j=1
    while(j<len(data[i])):
        k+=data[i][j]
        j+=1
    sum_list.append([i+1,k])

import matplotlib.pyplot as plt
print("(7)の答えを表示する")

biseki=[]
eigo=[]
programing=[]
for i in range(100):
    biseki.append(a[i][2])
    eigo.append(a[i][1])
    programing.append(a[i][4])

plt.scatter(biseki,eigo)
plt.show()

plt.scatter(biseki,programing)
plt.show()

import numpy as np

print("(8)の答えを表示する")

def hyouka(n):
    if(n<60):
        return 'D'
    elif(n<70):
        return 'C'
    elif(n<80):
        return 'B'
    elif(n<90):
        return 'A'
    else:
        return 'S'

tani=[]

for i in range(100):
    I=[]
    I.append(hyouka(a[i][1]))
    I.append(hyouka(a[i][2]))
    I.append(hyouka(a[i][3]))
    I.append(hyouka(a[i][4]))
    tani.append(I)

biseki=[]
eigo=[]
programing=[]
daisuu=[]
for i in range(100):
    biseki.append(tani[i][1])
    eigo.append(tani[i][0])
    programing.append(tani[i][3])
    daisuu.append(tani[i][2])

def cal(n):
    P=[0,0,0,0,0]
    for j in range(100):
            if(n[j]=='D'):
                P[0]+=1
            elif(n[j]=='C'):
                P[1]+=1
            elif(n[j]=='B'):
                P[2]+=1
            elif(n[j]=='A'):
                P[3]+=1
            else:
                P[4]+=1
    return P
            
fig,axs=plt.subplots(2,2)

axs[0,0].pie(cal(biseki),labels=('D','C','B','A','S'))
axs[0,0].set_title('biseki')

axs[0,1].pie(cal(eigo),labels=('D','C','B','A','S'))
axs[0,1].set_title('eigo')

axs[1,0].pie(cal(programing),labels=('D','C','B','A','S'))
axs[1,0].set_title('programing')

axs[1,1].pie(cal(daisuu),labels=('D','C','B','A','S'))
axs[1,1].set_title('daisuu')
fig.suptitle('(8)')
plt.show()

print("(9)の答えを表示する")

def sumf(n,c):
    s=[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
    for k in range(100):
        for i in range(20):
            for j in range(5):
                if(n[k][c]==5*i+j):
                    s[i]+=1
    return s




x=np.arange(0,100,5)
fig,axs=plt.subplots(2,2)
axs[0,0].bar(x,sumf(a,1))
axs[0,0].set_title('eigo')

axs[0,1].bar(x,sumf(a,2))
axs[0,1].set_title('biseki')

axs[1,0].bar(x,sumf(a,3))
axs[1,0].set_title('daisuu')

axs[1,1].bar(x,sumf(a,4))
axs[1,1].set_title('programing')

plt.show()

'''
【生成AI利用ログ】
・新しく理解した点：
NumPy配列とリストの構造的違いや、Matplotlibのplt.subplots()が(Figure, Axes)のタプルを返すため、figを使わずともアンパック（fig, axs）が文法上必須であるという内部仕様を理解した。

・ユーザが努力した点：
エラーの表面的解消に留まらず、「なぜfigが必要か？」とAIの提示コードに論理的な疑問を投げかけ、根拠を追求した。この批判的思考を通じ、課題要件を満たす全体コードを粘り強く完成させた点。

・生成AIの間違いを指摘できた点：
AIの明確な誤答はなかったが、提示されたコード（fig, axs）を盲信せず、事実確認と論理的必然性を問い質すスタンスを維持できた。
'''