# 量子鍵配送のシミュレーション（挑戦課題11：Eveの盗聴ありVer 開発テンプレート）

import numpy as np
import math
import random

# (1)Aliceは授業で扱った量子もつれ[[1/sqrt(2),0],[0,1/sqrt(2)]]の粒子のペアを1000個用意する。
# これらを(c1(0),c2(0)),...,(c1(999),c2(999))としておく。
# (2)Aliceはc2(0),...,c2(999)をBobに送信する…が、途中でEveが盗み取る。
# (3)Alice、Bob、そして盗聴者Eveはランダムな1000個の0,1,2を要素とするリストをそれぞれ取得し、l1, l2, leとする。

c = []
for i in range(1000):
    c.append([[1/math.sqrt(2), 0], [0, 1/math.sqrt(2)]])
c1 = []
c2 = []
for i in range(1000):
    c2.append(c[i][1])
    c1.append(c[i][0])

l = [0, 1, 2]
l1 = []
l2 = []
le = []  # 【追加】Eveの測定基底用のリスト

for i in range(1000):
    l1.append(random.choice(l))
    l2.append(random.choice(l))
    le.append(random.choice(l))  # 【追加】Eveもランダムに0, 1, 2を選択

print("Alice、Bob、Eveはランダムに以下を取得")
print("Alice: l1")
print(l1[:20], "...(略)")
print("Bob: l2")
print(l2[:20], "...(略)")
print("Eve: le (盗聴者の基底)")
print(le[:20], "...(略)")


# 観測の結果を記録するリスト
kiroku1 = []
kiroku_eve = []  # 【追加】Eveの観測記録（0:遮断, 1:通過）
kiroku2 = []


# 以下の1000回のループの中で、物理現象（測定による状態の収縮と再送信）を
# 時系列に沿って厳密にシミュレートしてください。


for i in range(1000):
    
    kiroku1.append(random.choice([0,1]))
    pass


    # ---------------------------------------------------------------------
    # Step 2: Eveの盗聴と測定（量子もつれの破壊）
    # ---------------------------------------------------------------------
    # 【TODO】Aliceの測定結果(kiroku1[i])と、Eveの選んだ基底(le[i])を比較します。
    #         - AliceとEveの基底が「同じ」場合：Aliceと同じ結果(100%の確率)になります。
    #         - AliceとEveの基底が「違う」場合：マリュスの法則に基づき、
    #           特定の確率（例：25%で一致、75%で不一致など。幾何学的な関係を要確認）で
    #           通過(1)か遮断(0)かが決定します。
    #         決定した結果を kiroku_eve に append してください。

    if(l1[i]==le[i]):
        if(kiroku1[i]==0):
            kiroku_eve.append(0)
        else:
            kiroku_eve.append(1)

    else:
        if(kiroku1[i]==1):
            kiroku_eve.append(np.random.choice([0,0,0,1]))
        elif(kiroku1[i]==0):
            kiroku_eve.append(np.random.choice([1,1,1,0]))

    pass


    # ---------------------------------------------------------------------
    # Step 3: Eveによる偽造粒子の生成とBobへの再送信
    # ---------------------------------------------------------------------
    # 【TODO】Eveの測定結果(kiroku_eve[i])と基底(le[i])の組み合わせに基づき、
    #         Bobに送りつける「状態ベクトル」を決定します（条件a〜f）。
    sent_vector=[0,0]
    if(le[i]==0):
        if(kiroku_eve[i]==1):
            sent_vector=[1, 0]
        else:
            sent_vector=[0, 1]
    elif(le[i]==1):
        if(kiroku_eve[i]==1):
            sent_vector=[1/2, math.sqrt(3)/2]
        else:
            sent_vector=[-math.sqrt(3)/2, 1/2]
    elif(le[i]==2):
        if(kiroku_eve[i]==1):
            sent_vector=[-1/2, math.sqrt(3)/2]
        else:
            sent_vector=[math.sqrt(3)/2, 1/2]

    pass

    # 【TODO】BobはEveから送られてきた状態ベクトルを、自身の基底 l2[i] で測定します。
    #         - Eveの基底(le[i]) と Bobの基底(l2[i]) が「同じ」場合：
    #           Eveの測定結果(kiroku_eve[i])が100%そのままBobの結果になります。
    #         - Eveの基底(le[i]) と Bobの基底(l2[i]) が「違う」場合：
    #           送られてきたベクトルと、Bobの偏光板の角度の関係から「通過する確率」を計算し、
    #           random.choices 等を使って、通過(1)か遮断(0)かを判定します。
    #         決定した結果を kiroku2 に append してください。
    bob_vector=[0,0]
    if(l2[i]==0):
        bob_vector=[1,0]
    elif(l2[i]==1):
        bob_vector=[1/2, math.sqrt(3)/2]
    elif(l2[i]==2):
        bob_vector=[-1/2, math.sqrt(3)/2]
        
    if(le[i]==l2[i]):
        kiroku2.append(kiroku_eve[i])
    else:
        if(random.random()<np.dot(bob_vector,sent_vector)**2):
            kiroku2.append(1)
        else:
            kiroku2.append(0)
    pass


print("Aliceの記録 kiroku1")
print(kiroku1[:50], "...(略)")
print("Eveの記録 kiroku_eve")
print(kiroku_eve[:50], "...(略)")
print("Bobの記録 kiroku2")
print(kiroku2[:50], "...(略)")


# (6)BobとAliceはランダムに500個0,...,999の中から選び、その500の記録のうち
# 通過と遮断が一致している個数を確認する。また、同じ l1[i] == l2[i] を選んだ時に、
# 同じ結果になっているか（エラーが起きていないか）を検証する。

j = []
for i in range(1000):
    j.append(i)

np.random.shuffle(j)
junretsu1 = []
junretsu2 = []
for i in range(500):
    junretsu1.append(j[i])
    junretsu2.append(j[500+i])

# 選んだリストでの一致した個数をcount_check1とし計算する
count_check1 = 0
count_check2 = 0

# 【TODO】junretsu1（検証用500個）のインデックスを使ってループを回します。
for i in range(500):
    idx = junretsu1[i]
    if(kiroku1[idx]==kiroku2[idx]):
        count_check1+=1
        
    if(l1[idx]==l2[idx]):
        if(kiroku1[idx]!=kiroku2[idx]):
            count_check2+=1
    pass

print("(6)の盗聴テストをする")
print("検証に使用したインデックス（最初の20個）:", junretsu1[:20])
print("通過と遮断が一致している個数は: {}".format(count_check1))
print("【重要】l1[i]==l2[i] なのに kiroku1[i]==kiroku2[i] とならなかった（盗聴痕跡）個数は: {}".format(count_check2))


# (7) (6)で選ばなかった500個のうちl1[i]=l2[i]となるiについて小さい順に、
# kiroku1[i]を並べた列が秘密鍵となる。

## 【TODO】junretsu2（残りの500個）から、l1 == l2 となる要素を抽出して鍵を生成
himitsu_kagi = [] 
# ※内包表記、またはループ処理で kiroku1 から秘密鍵を抽出してください。
for i in range(500):
        idx = junretsu2[i]
        if(l1[idx]==l2[idx]):
            himitsu_kagi.append(kiroku1[idx])
print("秘密鍵は")
print(himitsu_kagi)
print("秘密鍵の長さは {} である。".format(len(himitsu_kagi)))

# =========================================================================
# 【生成AIとの対話ログ・振り返りまとめ】
# 
# ■ 新しく理解した点
# 量子鍵配送における盗聴検知の本質を理解した。Eveの観測に伴う状態の収縮と、
# ボルンの規則（内積の2乗）に基づく通過確率により、本来100%一致するはずの
# 基底一致ペアに約25%の明確な不一致（痕跡）が生じる数理モデルを深く学んだ。
# 
# ■ ユーザが努力した点
# 単なる確率の辻褄合わせから、状態ベクトルの生成と再送信という物理現象の
# 時系列に沿ったリレー構造へコードを自力で組み替えた。手書きで期待値の
# 導出や量子複製不可能定理の考察を行い、統計の真意を批判的に検証した。
# 
# ■ 生成AIの間違いを指摘・修正した点
# 対話の過程で、確率配分の論理的矛盾や、存在しない標準関数（math.dot）の
# 誤用を鋭く見抜き、np.dotへの変更や正確な確率適用へと見事に軌道修正させた。
# =========================================================================