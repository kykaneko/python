import math
def yogen(a,b,c):


    if(type(a) == int and type(b) == int and type(c) == int):
        c =a**2 + b**2 -2*a*b*math.cos(math.radians(c))
        if (a+b>math.sqrt(c) and b+math.sqrt(c)>a and a+math.sqrt(c)>b):
            return math.sqrt(c)
        else:
            return False
    else:
        return False
    
print(yogen(3,4,90))
print(yogen(3,4,170))
print(yogen(3,4,"60"))

# 【生成AIとの対話ログ・振り返り】
# 新しく理解した点：math.cosがラジアンを引数に取るためmath.radiansによる変換が必要な点、および余弦定理をプログラム上で実装する手順を理解しました。
# ユーザが努力した点：計算機能の実装に加え、入力値に対するint型の制約や、数学的な「三角形の成立条件」を判定するロジックを独自に追加しており、意図しない入力や図形として成立しないケースへの配慮がなされています。
# コードのわかりやすさ：処理の階層構造がif文のネストで論理的に整理されています。計算結果を一度変数に格納してから判定に移る流れが明確で、デバッグ用のprint文を含めたテストコードも適切に配置されており、非常に完成度の高い実装です。