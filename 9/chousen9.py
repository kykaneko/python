# オリジナルゲーム「コーナー争奪〇×ゲーム」解析プログラム
# l[0] l[1] l[2]
# l[3] l[4] l[5]
# l[6] l[7] l[8]

def check(x, y, z):
    if x == y == z == 1: return 1
    if x == y == z == 2: return 2
    return 0

# 指定したプレイヤーの「角」の取得数をカウントする関数
def count_corners(l, player):
    corners = [0, 2, 6, 8] # 4つの角のインデックス
    return sum(1 for i in corners if l[i] == player)

# 盤面評価関数：0(続行), 1(先手勝), 2(後手勝) を返す
def evaluate_board(l, h):
    # 1. 3つ並びの判定（通常勝利）
    lines = [
        (0,1,2), (3,4,5), (6,7,8), # 横
        (0,3,6), (1,4,7), (2,5,8), # 縦
        (0,4,8), (2,4,6)           # 斜め
    ]
    for x, y, z in lines:
        res = check(l[x], l[y], l[z])
        if res != 0: return res
            
    # 2. 空きマスがあれば続行
    if 0 in l: return 0
        
    # 3. 引き分け時の特殊判定（コーナー判定 ＋ ハンデh）
    score1 = count_corners(l, 1)
    score2 = count_corners(l, 2) + h

    if score1 > score2:
        return 1 # 先手の角スコアが高い
    else:
        return 2 # 同点、または後手の角スコアが高い場合は後手勝利

# 先手の手番における探索関数
def sente_shouhai(l, h):
    eval_res = evaluate_board(l, h)
    if eval_res != 0: return eval_res
        
    for i in range(9):
        if l[i] == 0:
            new_l = l.copy()
            new_l[i] = 1
            if gote_shouhai(new_l, h) == 1:
                return 1 # 先手の必勝ルート発見
    return 2 # 全滅なら後手必勝

# 後手の手番における探索関数
def gote_shouhai(l, h):
    eval_res = evaluate_board(l, h)
    if eval_res != 0: return eval_res

    for i in range(9):
        if l[i] == 0:
            new_l = l.copy()
            new_l[i] = 2
            if sente_shouhai(new_l, h) == 2:
                return 2 # 後手の必勝ルート発見
    return 1 # 全滅なら先手必勝

# 初期状態からゲームをシミュレートする関数
def game(h): 
    initial_board = [0, 0, 0, 0, 0, 0, 0, 0, 0]
    return sente_shouhai(initial_board, h)

# ハンデ(h)を 0～3 まで変化させて必勝者を解析
if __name__ == "__main__":
    for h in range(4):
        winner = game(h)
        winner_str = "先手必勝" if winner == 1 else "後手必勝"
        print(f"ハンデ h={h} の時: {winner_str}")


# 【生成AIとのやり取りログ・振り返り】
# 
# ・新しく理解した点：
# ミニマックス法によるゲーム木探索の真の構造を理解した。人間の直感的な線形思考
# （乱数検証やパッチ当て）と再帰ツリーの論理のズレに気づき、「盤面評価」と「探索」
# を分離する設計原則や、相手の完璧な反撃を前提に最善手を抽出するAIの強さの
# 本質（最悪のケースの想定）を客観的に学ぶことができた。
# 
# ・ユーザが努力した点：
# 複雑な再帰コードに独自ルール（コーナー争奪）やハンデを実装するため試行錯誤した。
# 直感に反する結果に対し「一本道にならないのか」「後手が勝つルートもあるのになぜ
# 結果が変わらないのか」と根本的な疑問を言語化し、論理的本質を掴むまで思考を深めた。
# 
# ・生成AIの間違いを指摘できた点：
# 明確な誤りの指摘ではないが、解説を鵜呑みにせず「これってこういう解釈であってる？」
# と自身の言葉で再定義して壁打ちを行ったことで、AIからより高解像度な論理的裏付けを
# 引き出し、アルゴリズムへの理解を確固たるものにすることができた。