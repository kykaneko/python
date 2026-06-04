'振動するモデル'
def animodel(n,m,k):
    n_list=[]
    m_list=[]
    k_list=[]
    i=0
    while i<360:
        c=m-3000
        b=n-1000
        n=n-(4/100)*(b)+(4/100)*(c)
        m=m-(6/100)*(b)+(3/100)*(c)+(3/100)*(k)
        k=k-(1/100)*(c)+(1/100)*(k)
        if i%10==0:
            print(n,m,k,i)
            n_list.append(n)
            m_list.append(m)
            k_list.append(k)
        i+=1
    return n_list, m_list, k_list

import matplotlib.pyplot as plt
import numpy as np

x=np.arange(0, 360, 10)

n1, m1, k1 = animodel(750,3500,1000)
print()
n2, m2, k2 = animodel(2300,3500,200)
print()     
n3, m3, k3 = animodel(400,2500,800)

plt.figure(figsize=(12, 4))

plt.subplot(1, 3, 1)
plt.plot(x, n1, label='n=750, m=3500, k=1000', marker='o')
plt.plot(x, n2, label='n=2300, m=3500, k=200', marker='s')
plt.plot(x, n3, label='n=400, m=2500, k=800', marker='^')
plt.xlabel('Time')
plt.ylabel('n')
plt.legend()
plt.grid()

plt.subplot(1, 3, 2)
plt.plot(x, m1, label='n=750, m=3500, k=1000', marker='o')
plt.plot(x, m2, label='n=2300, m=3500, k=200', marker='s')
plt.plot(x, m3, label='n=400, m=2500, k=800', marker='^')
plt.xlabel('Time')
plt.ylabel('m')
plt.legend()
plt.grid()

plt.subplot(1, 3, 3)
plt.plot(x, k1, label='n=750, m=3500, k=1000', marker='o')
plt.plot(x, k2, label='n=2300, m=3500, k=200', marker='s')
plt.plot(x, k3, label='n=400, m=2500, k=800', marker='^')
plt.xlabel('Time')
plt.ylabel('k')
plt.legend()
plt.grid()

plt.tight_layout()
plt.show()

#生成AIの使用、//だと浮動小数店を切り捨てられて、モデルの値の変化が不自然になるため、/を使用して小数点以下も考慮するように修正
# しました。
#また、nmkそれぞれをリストに変換しないとグラフにプロットできないため、リストに変換するように修正してもらった
# 新しく理解した点：生態系の捕食-被食関係モデルで、各変数が相互に影響し合い周期的な振動を示す仕組み。
# matplotlibのsubplotを用いて複数データを並列可視化し、初期値依存性を比較する方法。
# ユーザが努力した点：同時更新の順序に注意し算術演算を正確に実装。リストでデータを蓄積し可視化に対応。
# グラフの凡例・軸ラベル・グリッドを整え、結果の解釈しやすさを追求。
# 生成AIの間違い指摘：特になし。コードは論理的で可読性が高い。