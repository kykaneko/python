import math

def yogen1(a,b,C):


    c =a**2 + b**2 -2*a*b*math.cos(math.radians(C))
    if (a+b>math.sqrt(c) and b+math.sqrt(c)>a and a+math.sqrt(c)>b):
        return math.sqrt(c)
    else:
        return False
    
def yogen2(a,b,c):

        d=(a**2 -b**2+c**2)/(2*a*c)
        if (d>=-1 and d<=1):
            e=math.acos(d)
            return math.degrees(e)
        else:
            return False

def yogen3(a,b,B):
    sinA =a*math.sin(math.radians(B))/b
    A=math.degrees(math.asin(sinA))
    C=180-A-B
    if(C>0):
        return(yogen1(a,b,C))
    else:        return False

def yogen4(a,b,B):
    sinA =a*math.sin(math.radians(B))/b
    A=math.degrees(math.asin(sinA))
    A=180-A
    D=180-B-A

    return(yogen1(a,b,D))

def seigen(a,A,B):
    b =a*math.sin(math.radians(B))/math.sin(math.radians(A))
    return b

def seigen2(a,A,b):
    sinB=b*math.sin(math.radians(A))/a
    B=math.degrees(math.asin(sinB))
    return B



def mondai1():
    print("問題１の解答")
    x=yogen1(8, 7, 120)
    print("x={}".format(x))

def mondai2():
    print("問題２の解答")
    x=yogen2(6, 21**(1/2), 3**(1/2))
    print("x={}".format(x))

def mondai3():
    print("問題３の解答")
    x=yogen3(3**(1/2), 1, 30)
    print("x={}".format(x))
    y=yogen4(3**(1/2), 1, 30)
    print("y={}".format(y))

def mondai4():
    print("問題４の解答")
    x=seigen(6**(1/2), 45, 60)
    print("x={}".format(x))


mondai1()
mondai2()
mondai3()
mondai4()

def mondaiA():
    EDC=yogen2(4,7,6)
    ADE=180-EDC
    BDE=ADE/2
    DEC=yogen2(4,6,7)
    BED=180-DEC
    DBE=180-BDE-BED
    print("問題Aの解答")
    print(seigen(4,DBE,BDE))

def mondaiB():
    DE=seigen(2**(1/2),120,15)
    EB=1-DE
    AB=seigen(1,15,30)
    AE=yogen1(EB,AB,45)
    AD=yogen1(AE,DE,60)
    ADB=180-seigen2(AD,60,AE)
    print("問題Bの解答")
    print(ADB)



mondaiA()#14
mondaiB()#105


# 【生成AIとのやりとりログ まとめ】
#
# 【新しく理解した点】
# ・正弦定理・余弦定理を関数化して組み合わせることで複雑な三角形問題を
#   段階的に解けることを理解した。
# ・seigen2（arcsin）は鈍角に対して補角を返す曖昧性があり、
#   鈍角が想定される場合は180から引く必要があることを学んだ。
#
# 【ユーザが努力した点】
# ・yogen1〜4やseigenなど汎用関数を自力で設計・実装した。
# ・mondaiAではDBE=180-BDE-BDEというタイポを自ら気づき質問した。
# ・mondaiBでは点Eの定義（DBとACの交点）を自分で把握しており、
#   AIの誤った前提を正確に指摘・訂正した。
#
# 【生成AIの間違いを指摘できた点】
# ・AIはEをBC上の点と誤解し的外れな分析をしたが、
#   ユーザが「EはDBとACの接点」と明確に訂正し、
#   正しい解法の方向性に導いた。これにより正答105°が得られた。