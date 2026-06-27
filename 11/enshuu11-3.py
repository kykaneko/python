import random
import numpy as np

t=0
p=0
N=10000
n=9#カードを配る人数(課題は九人(54の倍数))
m=int(54/n)
while(t<N):
    card=[]
    for i in range(53):
        card.append([i])
    random.shuffle(card)
    a=[[],[],[],[],[],[],[],[],[]]
    for i in range(n):
        for c in range(m):
            if((m)*i+c<53):
                a[i].append(card[6*i+c])
    flag=False
    for i in range(n):
        j=0
        while(j <len(a[i])):
            k=j+1
            while(len(a[i])>k):
                if(a[i][j][0]%13==a[i][k][0]%13 and (a[i][j][0]!=52 and a[i][k][0]!=52)):
                    del a[i][k]
                    del a[i][j]
                    j=-1
                    if(len(a[i])==0 and flag==False):
                        p+=1
                        flag=True
                    break
                k+=1
            j+=1
    t+=1
print(p/N)

"""
【生成AI利用ログ】
[新しく理解した点]
配列内の要素を論理削除（-1代入等）で処理する際に生じる状態管理の複雑化と、物理削除（del）による構造的解決の優位性を客観的に理解した。また、要素削除に伴うインデックス変動（Off-by-oneエラー）の発生原理と、その回避のための論理的条件設定を学んだ。

[ユーザが努力した点]
AIが提示した別解を盲信・丸写しせず、自身の初期設計（whileループによるインデックス直接操作）の構造的欠陥と向き合い、自力でデバッグを完遂した点。さらに、AIが把握していなかった課題特有の条件（53枚目のジョーカーの除外処理）を独自にコードへ実装しきった。

[生成AIの間違いを指摘できた点]
AIは前回の試行まで課題の目的関数を誤認しており「9人全員のなかで手札が空になる期待値（p/N/9）」を算出する誤った計算式を提示していた。私はAIの統計的誤謬を看破し、真の要件である「ゲーム内で誰か1人でも上がっている確率」を満たすため、flag変数を導入して事象を正しく修正・定義（p/N）した。
"""