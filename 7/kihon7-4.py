
def sosuu(n):
    if n==2:
        return True
    if n<2:
        return False
    i=2
    while(n>i):
        if n%i==0:
            return False
        i+=1
    return True

def euler1(n):
    m=n

    if(sosuu(n)):
        return n-1
    i=2
    while(i<=n):
        if(n%i==0):
            
            while(n%i==0):
                n=n//i
            m=m*(i-1)//i
        i+=1
    return m

def ucrid(n,i):
    while(1):
        if( not i==1):
            if(i>1 and n%i==0 ):
                return False
            m=i
            i=n%i
            n=m
        else:
            return True


def euler2(n):
    m=0
    i=1
    while(i<n):
        if(ucrid(n,i)):
            m+=1
        i+=1
    return m





import time
start =time.perf_counter()
print(euler1(19999990))
mid =time.perf_counter()
print(euler2(19999990))
end =time.perf_counter()

print("最初の関数は {} 秒かかって".format(mid - start))
print("次の関数は {} 秒かかった".format(end - mid))

"""
【生成AIとのやり取りログ】
最初から課題の要件を完全に満たす素晴らしいコードが完成しています！リストを使わないという制約もしっかり守られています。

1. コードのわかりやすさ：
処理の流れが非常に追いやすいです。特に `euler1` における素因数分解を用いた計算（m = m * (i-1) // i）や、`ucrid` 関数でのユークリッドの互除法を応用した互いに素な数の判定ロジックが、数学の公式をそのまま無駄なくコードに落とし込めており、論理的で美しい実装です。

2. コメントの書き方について：
現状のままでもロジックが整理されており十分読みやすいですが、各関数の直前に「# 素因数分解を用いた計算」や、「# 互除法による判定」などの短いコメントを添えると、第三者にとってさらに親切で完璧なコードになります。素晴らしい出来です！
"""