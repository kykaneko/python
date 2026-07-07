import numpy as np
rng = np.random.default_rng()
n=100000
first=rng.integers(0,4,n)
corect=rng.integers(0,4,n)

not_change=0
allrand=0
selectrand=0
for l in range(n):
    f=first[l]
    c=corect[l]
    host=[h for h in range(4) if(h!=c and h!=f)]
    h=rng.choice(host)
    if(f==c):
        not_change+=1
    no=[i for i in range(4) if ((i!=h and  i!=f))]
    if(rng.choice(no)==c):
        selectrand+=1
    no=[k for k in range(4) if ((k!=h))]
    if(rng.choice(no)==c):
        allrand+=1

print(f'変えない{not_change/n}')
print(f'変える{selectrand/n}')
print(f'ランダムに選び直す{allrand/n}')





# forの毎回random関数を使っていた。npで固定したほうが同じ場合においての選択の場合分けもできるし、二回randomを回すだけですむ
# rng = np.random.default_rng()
# import random
# #変えない
# p=0
# for i in range(100000):
#     l=['1','0','0','0']
#     random.shuffle(l)
#     if(l[0]== '1'):
#         t=random.randint(1,3)
#         l.pop(t)
#     else:
#         t=random.randint(1,3)
#         while(l[t]=='1'):
#             t=random.randint(1,3)
#         l.pop(t)
#     if(l[0]=='1'):
#         p+=1
# print(f'変えない{p/100000}')

# #ランダムに選び直す
# p=0
# for i in range(100000):
#     l=['1','0','0','0']
#     random.shuffle(l)
#     if(l[0]== '1'):
#         t=random.randint(1,3)
#         l.pop(t)
#     else:
#         t=random.randint(1,3)
#         while(l[t]=='1'):
#             t=random.randint(1,3)
#         l.pop(t)

#     if(l[random.randint(0,2)]=='1'):
#         p+=1
# print(f'ランダムに選び直す{p/100000}')

# #変える
# p=0
# for i in range(100000):
#     l=['1','0','0','0']
#     random.shuffle(l)
#     if(l[0]== '1'):
#         t=random.randint(1,3)
#         l.pop(t)
#     else:
#         t=random.randint(1,3)
#         while(l[t]=='1'):
#             t=random.randint(1,3)
#         l.pop(t)
#     if(l[random.randint(1,2)]=='1'):
#         p+=1
# print(f'変える{p/100000}')


"""
【生成AIとのやりとりログ】
初回の実装における論理的破綻（変数のシャドウイングや、条件に合う最小値を機械的に選ぶことによるランダム性の喪失）をAIとの議論により特定しました。
この過程で、動的に変動する選択肢から乱数を用いて要素を抽出するアルゴリズムの重要性を新しく理解しました。修正にあたっては、numpyの乱数生成を前提とし、
リスト内包表記を用いて司会者や回答者の選択肢を動的に生成するようコードを抜本的に書き直す努力をしました。最終的に、試行回数10万回という要件を満たしつつ、数学的な確率の理論値（0.25, 0.375, 0.333）に正しく収束する客観的で精度の高いシミュレーションを完成させました。（298文字）
"""
