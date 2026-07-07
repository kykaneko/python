print("(1)")
strn="aorgrqcjgtozbpqfcymggyvi"
str1="abcdefghijklmnopqrstuvwxyz"
list1=[]
for J in range(len(strn)):
    list1.append(str1.index(strn[J]))
str0=''
str2=''
str4=''
list3=[]
str3="the"

#再帰ユニグマ関数

for i in range(26):#ランダムに26通り分試す
    str0=''
    str2=''
    list3=[]
    for t in range(len(strn)):
        if(t==0):
            str0+=(str1[list1[0]])
        else:
            str0+=(str1[(-(list1[t-1]*i)+list1[t])%26])
    for k in range(len(strn)): #逆じゅん
        str2+=(str0[len(strn)-k-1])
    for J in range(len(strn)):
        list3.append(str1.index(str2[J]))
    for I in range(26):
        str4=''
        for t in range(len(strn)):
            if(t==0):
                str4+=(str1[list3[0]])
            else:
                str4+=(str1[(-(list3[t-1]*I)+list3[t])%26])
        if(str3 in str4):
            print(str4)
'''
【生成AIとのやりとりログ】
・AIを使った点：エニグマA解読アルゴリズムの論理整理と、作成したPythonコードのステップごとの動作確認・デバッグに使用。答えやコードは直接聞かず、思考を整理するための壁打ち相手とした。
・ユーザが努力した点：暗号化の逆操作となる復号ロジック（前の文字の影響を引く処理）をコードに落とし込み、for文を用いた全探索の2重ループと文字列の逆順処理を自力で実装・修正しきったこと。
・新しく理解した点：モジュロ演算（% 26）の性質により、無限の鍵を試す必要がなく0〜25の26通りで全探索が完結する数学的構造。また、多重ループ処理における変数リセットの適切な配置。
・生成AIの間違いを指摘できた点：特になし。自身のコードの変数参照ズレ（list1とlist3）を特定する過程で、ロジックの修正を主導した。
'''

print("(2)")
str0='prgoostmrethcadcnmnnayedsagodreimrwutoehduasazxrtn'
str1=''
str2=''
for i in range(25):
    str1+=str0[i]
for i in range(25):
    str2+=str0[i+25]
S=[]
L=[]
for a in range(5):
    for b in range(5):
        if(b not in [a]):
            for c in range(5):
                if(c not in [a,b]):
                    for d in range(5):
                        if(d not in [a,b,c]):
                            for e in range(5):
                                if(e not in [a,b,c,d]):
                                    L.append([a,b,c,d,e])

for i in range(120):
    str4=''
    for j in range(5):#それぞれの変換
        for k in range(5):
            str4+=str1[j*5+L[i][k]]
    for s in range(120):
        str5=''
        for n in range(5):
            for m in range(5):
                str5+=str2[n*5+L[s][m]]
        str6=''
        for j in range(25):
            str6+=str4[j]
            str6+=str5[j]
        if('understand' in str6):
            print(str6)

"""
【生成AI使用ログ・自己評価】
本課題では、自作した暗号解読コードの論理的妥当性の検証にAIを活用しました。
当初から機能する完成したコードを提示し、「コードのわかりやすさ」と「コメントの書き方」について評価を受けました。標準ライブラリのブラックボックスに頼らずfor文を展開した設計や、「#それぞれの変換」など処理の意図を示す簡潔なコメントにより、120通りの鍵空間を探索するアルゴリズムの構造が直感的に伝わる点が長所です。
「新しく理解した点」は、奇数・偶数番目で独立したキーが使われた場合の探索空間の爆発的増加という暗号論的視点です。それを踏まえ「ユーザが努力した点」として、120×120（14,400通り）の二重ループを用いて、どのような前提条件でも確実に解読できる堅牢な総当たり攻撃コードへと自力で拡張・実装しました。
"""

print("(3)")

shutsudai3="lffmswqqmyaegemsemsieqmlglsfpbrxqpzfgpk"
import itertools
list0=list(itertools.permutations([0,1,2]))
for A in range(6):
    strn=""
    for i in range(13):
        for j in range(3):
            strn+=shutsudai3[3*i+list0[A][j]]

    str1="abcdefghijklmnopqrstuvwxyz"
    list1=[]
    for J in range(len(strn)):
        list1.append(str1.index(strn[J]))
    str0=''
    str2=''
    str4=''
    list3=[]
    #再帰ユニグマ関数

    for i in range(26):#ランダムに26通り分試す
        str0=''
        str2=''
        list3=[]
        for t in range(len(strn)):
            if(t==0):
                str0+=(str1[list1[0]])
            else:
                str0+=(str1[(-(list1[t-1]*i)+list1[t])%26])
        for k in range(len(strn)): #逆じゅん
            str2+=(str0[len(strn)-k-1])
        for J in range(len(strn)):
            list3.append(str1.index(str2[J]))
        for I in range(26):
            str4=''
            for t in range(len(strn)):
                if(t==0):
                    str4+=(str1[list3[0]])
                else:
                    str4+=(str1[(-(list3[t-1]*I)+list3[t])%26])
            s1=""
            s2=""
            s3=""
            for B in range(13):
                s1+=str4[B]
                s2+=str4[13+B]
                s3+=str4[26+B]
            for T in range(6):
                Q=''
                for B in range(3):
                    if(list0[T][B]==0):
                        Q+=s1
                    elif(list0[T][B]==1):
                        Q+=s2
                    else:
                        Q+=s3
                if "rikai" in Q:
                    print(Q)

"""
【生成AI使用ログ・自己評価】
本課題では、自作した暗号解読コードの論理構造の検証とデバッグにAIを活用しました。
「AIを使った点」は、暗号文の仕様解釈の妥当性確認と、多重ループ内における変数（Q）の初期化位置に関するバグの検出です。「新しく理解した点」は、1から3の順列暗号が意味するブロック適用の仕組み、および変数の適切なスコープ管理が出力汚染を防ぐために重要であるという点です。「ユーザが努力した点」は、当初の13!という組み合わせ爆発のリスクに対し、13文字ずつの3つの塊（s1, s2, s3）へと自力で分割・抽出し、それらを入れ替える独自の効率的な全探索アルゴリズムへと見事に再設計・実装した点です。
"""