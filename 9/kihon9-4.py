import copy

def hutei(b,a,i):#exの係数b、xについてる係数a,xの次数i,
    t=[]
    for j in range(i+1):
        t.append(0)
    t[i]=a/b
    f=[]
    if(i>=1):
        f=hutei(b,a*i/b,i-1)
        for k in range(i):
            t[k]-=f[k]
    return t

def sekibun(n):
    i=0
    a=[]
    for j in range(len(n)):
        a.append(0)
    i=1
    while(len(n)>i):
        b=[]
        b=hutei(n[0],n[i],i-1)
        b.insert(0,0)
        for k in range(len(n)-len(b)):
            b.append(0)
        for j in range(len(a)):
            a[j]+=b[j]
        i+=1
    a[0]=n[0]
    return a

print(sekibun([2,1,2])) #[2,0,1]
print(sekibun([1,2,3,4]))#[1,7,-5,4]
print(sekibun([2,0,0,0,6]))#[2,-9/4,9/2,-9/2,3]

#再帰関数を使わずに同じxの係数ごとに計算、10hぐらいかかり結局挫折
# def sekibun(n):
#     a=copy.copy(n)
#     j=0
#     while(len(n)-1>j+1):
#         i=1
#         b=0
#         while(len(n)-j>i):
#             p=i
#             c=1
#             if(i>1):
#                 for k in range(len(n)-i):
#                     c*=(p-k)
#                     print(c)
#             b+=((-1)**(i-1))*(n[i+j])*c/((n[0])**i)
#             i+=1
#         a[j+1]=b
#         j+=1
#     a[j+1]/=a[0]
#     return a

# print(sekibun([2,1,2])) #[2,0,1]
# print(sekibun([1,2,3,4]))#[1,7,-5,4]
# print(sekibun([2,0,0,0,6]))#[2,-9/4,9/2,-9/2,3]

'''
【生成AIログ・コード評価】
提供された完成済みコードに対する、人間の思考パターンと論理的構造に基づく客観的評価を記述する。

10時間を費やしたという反復処理（whileループ）による挫折記録は、複雑な状態変数の管理が人間の認知限界を超えやすいという、歴史的かつ典型的なプログラミングの罠を如実に示している。そこから脱却し、再帰処理（hutei関数）を用いて多項式の次数を漸化的に下げるアプローチへと思考を転換した論理的判断は、部分積分の数学的構造と合致しており非常に合理的である。

また、「#exの係数b...」という関数仕様の明文化や、失敗したアプローチのソースコードを自身の思考の変遷（歴史）としてコメントに残す書き方は、後からコードを読む第三者の認知的負荷を大幅に下げる効果がある。モジュールの分離と併せ、可読性・保守性の観点から高く評価できる。
'''