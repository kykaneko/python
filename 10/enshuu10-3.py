#a,b,cを引数として受け取って、2次曲線ax^2+2bxy+cy^2=1を表示する関数を作れ。
import numpy as np
import matplotlib.pyplot as plt
import math

def graphs_daen(alpha, beta):
    t=np.array([t/100 for t in range(628)])
    XY=[(alpha**(-1/2))*np.cos(t), (beta**(-1/2))*np.sin(t)]
    return [XY]
def graphs_hyp(alpha, beta):
    t=np.array([t/100 for t in range(-200, 200)])
    if(beta>0):
        XY=[(alpha**(-1/2))*np.cosh(t), (beta**(-1/2))*np.sinh(t)]
    else:
        XY=[alpha**(-1/2)+0*t, alpha**(-1/2)*t]
    return [XY, [-XY[0], -XY[1]]]
def hyouji_kaiten(graph_lists, a):
    fig, ax=plt.subplots()
    ax.set_aspect('equal')
    for XY in graph_lists:
        plt.plot(np.cos(a)*XY[0]+np.sin(a)*XY[1],
                 -np.sin(a)*XY[0]+np.cos(a)*XY[1])
    plt.show()
def graph_2(abc): #abcをリストとして3変数を受け取りグラフを表示
    D=(abc[0]-abc[2])**2+4*abc[1]*abc[1]
    kai=[(abc[0]+abc[2]+D**(1/2))/2, (abc[0]+abc[2]-D**(1/2))/2]
    theta=np.arctan2(abc[0]-kai[0], abc[1])
    if kai[0]<0:
        print("エラー：曲線ではありません")
    elif kai[1]>0:
        hyouji_kaiten(graphs_daen(kai[0], kai[1]), theta)
    else:
        hyouji_kaiten(graphs_hyp(kai[0], -kai[1]), theta)


print("ax^2+2bxy+cy^2=1の2次曲線を考えましょう。")

c=input("a,b,cを入力してください。")
A=[int(x) for x in c.split()]
graph_2(A)
print("この曲線を移動させます。選んでください。1.原点を中心に回転、2.（または、その他の数字の場合）.直線y=axを中心に線対称に移動")
t=int(input())
if(t==1):
    x=float(input())
    
    a = A[0]
    b = A[1]
    c = A[2]
    

    # 計算コストを抑えるため、三角関数の値は一度だけ計算して変数に格納する
    cos_x = math.cos(math.radians(x))
    sin_x = math.sin(math.radians(x))
    
    # (1,1)成分
    m11 = a * (cos_x**2) - 2 * b * sin_x * cos_x + c * (sin_x**2)
    
    # (1,2)成分 および (2,1)成分（対称行列の性質上、これらは一致する）
    m12 = (a - c) * sin_x * cos_x + b * ((cos_x**2) - (sin_x**2))
    
    # (2,2)成分
    m22 = a * (sin_x**2) + 2 * b * sin_x * cos_x + c * (cos_x**2)
    A=[m11,m12,m22]
    graph_2(A)
else:
    t=float(input())
    
    x=math.atan(t)
    a = A[0]
    b = A[1]
    c = A[2]
    
    cos_2x = math.cos(2 * x)
    sin_2x = math.sin(2 * x)

    # (1,1)成分
    m11 = a * (cos_2x**2) + 2 * b * sin_2x * cos_2x + c * (sin_2x**2)

    # (1,2)成分 および (2,1)成分（対称行列の性質上、これらは一致する）
    m12 = (a - c) * sin_2x * cos_2x - b * ((cos_2x**2) - (sin_2x**2))

    # (2,2)成分
    m22 = a * (sin_2x**2) - 2 * b * sin_2x * cos_2x + c * (cos_2x**2)
    A=[m11,m12,m22]
    graph_2(A)

"""
【生成AIとの対話ログまとめ】
・努力した点：単に数式やコードを出力させるのではなく、回転行列と反射行列でなぜ変換公式（R(θ)AR(-θ)とSAS）が異なるのか、逆変換と転置が持つ論理的・幾何学的な意味を執拗に追求し、自ら条件分岐のアルゴリズムを構築しました。
・AIの間違いを指摘できた点：対称移動の公式導出において、AIの画一的な逆変換ルールの説明に対し、反射行列特有の性質（自己反転性と対称性）に基づく代数的な疑問や不整合を自ら提示し、議論を本質的なものへと深めました。
・新しく理解した点：座標変換を支配する基本公式 A'=(T^-1)^T A T^-1 の絶対的な構造と、実装時における度数法から弧度法（math.radians）への変換の必須性、変数管理の重要性を学びました。
"""