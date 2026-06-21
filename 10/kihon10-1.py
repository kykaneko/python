import matplotlib.pyplot as plt
import numpy as np

def kaijou(n):
    c=1
    for i in range(n):
        c*=i+1
    return c


def sin(x,n):
    c=0
    i=1
    while(n>=2*i):
        c+=(-1)**(i-1)*(x**(2*i-1))/kaijou((2*i)-1)
        i+=1
    return c

t=np.arange(-5,5.01,0.01)
plt.figure(figsize=(9,9))
plt.axis([-5,5,-10,10])
plt.plot(t,np.sin(t),label='y1')
plt.plot(t,sin(t,7),label='y2')
plt.show()

'''
【生成AIとのやり取りログ】
■新しく理解した点
テイラー展開における交代級数の数学的性質をアルゴリズムに落とし込む方法。特に (-1)**(i-1) を用いた符号制御の論理的構造や、展開の次数とループ実行回数の関係性について理解を深めた。

■ユーザが努力した点
既存のライブラリ（math.factorial等）に安易に依存せず、階乗計算（kaijou関数）を自作し、基礎的な計算プロセスを自身で組み上げた点。また、AIからの論理的指摘（符号計算のバグ）を的確に解釈し、自身のソースコードの構造に合わせて破綻なく修正・統合させた。

■コードの分かりやすさ
階乗計算とテイラー展開の関数が論理的に分割されており、手続きが明確で可読性が高い。
'''