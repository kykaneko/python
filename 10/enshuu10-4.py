import numpy as np
import matplotlib.pyplot as plt


def animal(n,m,k):
    day_list=np.arange(1001)#一次元ベクトル
    y=[[],[],[]]
    y[0].append(n)
    y[1].append(m)
    y[2].append(k)
    matrix=np.array([[-4/100,4/100,0],[-6/100,3/100,3/100],[0,-1/100,1/100]])
    for i in range(1000):
        x=np.array([n-1000, m-3000, k])
        A=np.dot(matrix,x)
        A+=np.array([n,m,k])
        n=A[0]
        m=A[1]
        k=A[2]
        y[0].append(A[0])
        y[1].append(A[1])
        y[2].append(A[2])

    plt.plot(day_list,y[0],label='cat')
    plt.plot(day_list,y[1],label='rabbit')
    plt.plot(day_list,y[2],label='grass')
    plt.legend()
    plt.show()

animal(1000,1000,1000)

"""
【生成AIとのやり取りログまとめ】
・新しく理解した点：NumPyの1次元配列(3,)は、行列積計算において自動的に適切に解釈される事実。数式の視覚的形状（縦ベクトル）に縛られて過剰に .reshape(3,1) を適用すると、要素抽出時にスカラーではなく配列が返り、リストの次元汚染（inhomogeneous shape）を引き起こす論理的構造を理解した。
・ユーザが努力した点：度重なる ValueError や TypeError に対し、エラーのトレースバックを客観的に観察し、リストに格納されるデータ型の不一致（数値と配列の混在）という根本原因を粘り強く検証し続けた。
・生成AIの間違いを指摘できた点：AIが初期に提示した括弧の増減や reshape の多用が、かえって次元の複雑化を招く原因であった事実を浮き彫りにし、最終的にNumPyの仕様を活かした最も簡潔な1次元配列の実装へと軌道修正させた。
"""