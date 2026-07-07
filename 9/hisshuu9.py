import random
# l[0] l[1] l[2]
# l[3] l[4] l[5]
# l[6] l[7] l[8]
# によりリストlで盤面を表す
# 何も埋まってない状態を0で表し、
# 先手〇を1で表し、
# 後手×を2で表すことにする。

# l[0] l[1] l[2]
# l[3] l[4] l[5]
# l[6] l[7] l[8]
# 0:空き, 1:先手(〇), 2:後手(×)

def check(x, y, z):
    if x == y == z == 1:
        return 1
    if x == y == z == 2:
        return 2
    return 0

# プレイヤー(i)の点数を計算する関数として独立させる
def calc_score(l, i):
    p = 0
    if l[0] == l[3] == i: p += 1
    if l[1] == l[4] == i: p += 2
    if l[2] == l[5] == i: p += 3
    if l[3] == l[6] == i: p += 4
    if l[4] == l[7] == i: p += 5
    if l[5] == l[8] == i: p += 6
    if l[0] == l[1] == i: p += 7
    if l[3] == l[4] == i: p += 8
    if l[6] == l[7] == i: p += 9
    if l[1] == l[2] == i: p += 10
    if l[4] == l[5] == i: p += 11
    if l[7] == l[8] == i: p += 12
    return p

# 盤面の評価を1つの関数に統合
# 戻り値は必ず 0(続行), 1(先手勝), 2(後手勝) のいずれかにする
def evaluate_board(l, m):
    # 1. 3つ並びによる決着判定
    lines = [
        (0,1,2), (3,4,5), (6,7,8), # 横
        (0,3,6), (1,4,7), (2,5,8), # 縦
        (0,4,8), (2,4,6)           # 斜め
    ]
    for x, y, z in lines:
        res = check(l[x], l[y], l[z])
        if res != 0:
            return res
            
    # 2. 空きマスがあればゲーム続行
    if 0 in l:
        return 0
        
    # 3. 空きマスがなければ（引き分け状態なら）、課題の独自ルールで点数計算
    score1 = calc_score(l, 1)
    score2 = calc_score(l, 2) + m + 0.5
    
    if score1 > score2:
        return 1
    else:
        return 2

# 探索関数：盤面の評価は evaluate_board に任せ、自身は再帰探索のみを行う
def sente_shouhai(l, m):
    # まず現在の盤面を評価
    eval_res = evaluate_board(l, m)
    if eval_res != 0:
        return eval_res
        
    # 決着がついていなければ探索
    for i in range(9):#それぞれに1を入れてみてそれぞれを計算している。
        if l[i] == 0:
            new_l = l.copy()
            new_l[i] = 1
            if gote_shouhai(new_l, m) == 1:
                return 1 # 先手の勝つ道が1つでもあれば先手の勝ち
    return 2 # すべての分岐で先手が勝てないなら、後手の勝ち

def gote_shouhai(l, m):
    # まず現在の盤面を評価
    eval_res = evaluate_board(l, m)
    if eval_res != 0:
        return eval_res
        
    # 決着がついていなければ探索
    for i in range(9):
        if l[i] == 0:
            new_l = l.copy()
            new_l[i] = 2
            if sente_shouhai(new_l, m) == 2:
                return 2 # 後手の勝つ道が1つでもあれば後手の勝ち
    return 1 # すべての分岐で後手が勝てないなら、先手の勝ち

# mを与えてゲームの最終的な必勝者を返す関数
def game(m): 
    # 数学的な必勝法を求めるため、必ず初期状態（すべて0）から探索を開始する
    initial_board = [0, 0, 0, 0, 0, 0, 0, 0, 0]
    return sente_shouhai(initial_board, m)

# game(n)が先手勝ち(1)、game(n+1)が後手勝ち(2)となるnを探す
for n in range(30):
    if game(n) == 1 and game(n+1) == 2:
        print(f"条件を満たす n は: {n}")
        break

# def r():
#     return random.randint(0,2)

# def check(x, y, z):
#     if x == y == z == 1:
#         return 1
#     if x == y == z == 2:
#         return 2
#     else:
#         return 0

# # 先手の後に勝敗を判定する
# # 0は続行、1は先手の勝ち、2は後手の勝ち
# # 引き分けは後手の勝ち
# def sente_hantei(l):
#     if (check(l[0], l[1], l[2]) == 1
#         or check(l[3], l[4], l[5]) == 1
#         or check(l[6], l[7], l[8]) == 1
#         or check(l[0], l[3], l[6]) == 1
#         or check(l[1], l[4], l[7]) == 1
#         or check(l[2], l[5], l[8]) == 1
#         or check(l[0], l[4], l[8]) == 1
#         or check(l[2], l[4], l[6]) == 1):
#         return 1
#     p=0
#     i=1
#     if(l[0]==l[3] and l[0]==i):
#         p+= 1
#     if(l[1]==l[4] and l[1]==i):
#         p+= 2
#     if(l[2]==l[5] and l[2]==i):
#         p+= 3
#     if(l[3]==l[6] and l[3]==i):
#         p+= 4
#     if(l[4]==l[7] and l[4]==i):
#         p+= 5
#     if(l[5]==l[8] and l[5]==i):
#         p+= 6
#     if(l[0]==l[1] and l[0]==i):
#         p+= 7
#     if(l[3]==l[4] and l[3]==i):
#         p+= 8
#     if(l[6]==l[7] and l[6]==i):
#         p+= 9
#     if(l[1]==l[2] and l[1]==i):
#         p+= 10
#     if(l[4]==l[5] and l[4]==i):
#         p+= 11
#     if(l[7]==l[8] and l[7]==i):
#         p+= 12
#     q=p
#     i=2
#     if(l[0]==l[3] and l[0]==i):
#         p+= 1
#     if(l[1]==l[4] and l[1]==i):
#         p+= 2
#     if(l[2]==l[5] and l[2]==i):
#         p+= 3
#     if(l[3]==l[6] and l[3]==i):
#         p+= 4
#     if(l[4]==l[7] and l[4]==i):
#         p+= 5
#     if(l[5]==l[8] and l[5]==i):
#         p+= 6
#     if(l[0]==l[1] and l[0]==i):
#         p+= 7
#     if(l[3]==l[4] and l[3]==i):
#         p+= 8
#     if(l[6]==l[7] and l[6]==i):
#         p+= 9
#     if(l[1]==l[2] and l[1]==i):
#         p+= 10
#     if(l[4]==l[5] and l[4]==i):
#         p+= 11
#     if(l[7]==l[8] and l[7]==i):
#         p+= 12
#     if(p<q):
#         return p
#     return p


# # 後手の後に勝敗を判定する
# # 0は続行、1は先手の勝ち、2は後手の勝ち
# # 引き分けは後手の勝ち
# def gote_hantei(l):
#     if (check(l[0], l[1], l[2]) == 2
#         or check(l[3], l[4], l[5]) == 2
#         or check(l[6], l[7], l[8]) == 2
#         or check(l[0], l[3], l[6]) == 2
#         or check(l[1], l[4], l[7]) == 2
#         or check(l[2], l[5], l[8]) == 2
#         or check(l[0], l[4], l[8]) == 2
#         or check(l[2], l[4], l[6]) == 2):
#         return 2
#     return 0

# # 先手が受け取る盤面で勝敗を判定
# def sente_shouhai(l, m):
#     if gote_hantei(l) == 2:
#         return 2
#     elif gote_hantei(l) == 1:
#         return 1
#     else:
#         for i in range(9):  # 画像の赤字修正を反映
#             if l[i] == 1 or l[i] == 2:
#                 continue
#             new_l = l.copy()
#             new_l[i] = 1
#             if gote_shouhai(new_l, m) == 1:
#                 return 1
#         if(gote_hantei(new_l)+m+0.5>sente_hantei(new_l)):
#             return 3
#     return -1


# # 後手が受け取る盤面で勝敗を判定（mパラメータを追加）
# def gote_shouhai(l, m):
#     if sente_hantei(l) == 2:
#         return 2
#     elif sente_hantei(l) == 1:
#         return 1
#     else:
#         for i in range(9):  # 画像の赤字修正を反映
#             if l[i] == 1 or l[i] == 2:
#                 continue
#             new_l = l.copy()
#             new_l[i] = 2
#             if sente_shouhai(new_l, m) == 2:
#                 return 2
#         return gote_hantei(new_l)

# def game(m): 
#     l=[r(),r(),r(),r(),r(),r(),r(),r(),r()]
#     v=sente_shouhai(l,m)
#     if v == 1:
#         return 0
#     elif v == 2:
#         return 0
#     elif(v==-1):
#         return 0
#     else:
#         return 1     

# for i in range(30):
#     t=0
#     c=0
#     for j in range(20):
#         if(not(game(i-1)==0 and game(i)==0)):
#             c+=1
#             if(game(i-1)==1 and game(i)==2):
#                 t+=1
#     print(c,t)
#     if(t==c):
#         print(i-1)



# v = sente_shouhai([1, 2, 1, 1, 2, 1, 2, 1, 2], m_value)
# if v == 1:
#     print("先手の勝利")
# elif v == 2:
#     print("後手の勝利")
# else:
#     print("エラー")


# v = sente_shouhai([0, 2, 0, 0, 1, 0, 0, 0, 0], m_value)
# if v == 1:
#     print("先手の勝利")
# elif v == 2:
#     print("後手の勝利")
# else:
#     print("エラー")


# 【生成AIとのやり取りログ・振り返り】
# 
# ・新しく理解した点：
# ゲーム木探索（ミニマックス法）における再帰アルゴリズムの構造を深く理解
# しました。盤面の「状態評価（点数計算）」と「次の手の探索」を完全に分離
# すべきことや、戻り値を統一しないと探索木が切断されることを学びました。
# また、初期盤面からの再帰呼び出し1回で全合法手を網羅できるため、乱数に
# よる検証は不要（証明の破綻を招く）という木構造の特性に気づけました。
# 
# ・ユーザが努力した点：
# 引き分け時の拡張ルールを実装すべく、既存のループへの条件追加や戻り値の
# 調整を重ねて試行錯誤しました。また、定数mの必勝性を証明するため、乱数を
# 使ったテストコードを自作し、あらゆる場面を検証しようとアプローチしました。
# 
# ・生成AIの間違いを指摘できた点：
# 明確な誤りの指摘ではありませんが、AIの提案に対して「一本道になるのでは」
# と論理的な疑問をぶつけたことで、再帰ツリーの分岐の詳細な解説を引き出し、
# ブラックボックス化していた思考の溝を埋めることができました。