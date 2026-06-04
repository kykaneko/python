#include <stdio.h>
int main(){
    int n;
    int sum=0;
    int v=0;
    int i=0;
    while(1){
        scanf("%d",&n);
        if(n==0){
            break;
        }
        sum+=n;
        v+=n*n;
        i++;
    }
    // 分散 = (2乗の平均) - (平均の2乗)
    printf("合計は%d\n平均は%lf\n分散は%lf\n",sum,(double)sum/i,(double)v/i-(double)sum*sum/(i*i));
}

/*
【生成AIとのやり取りログ】
最初から課題の要件（配列の使用禁止など）を完全に満たす素晴らしいコードが書けています！

1. コードのわかりやすさ：
while文とbreakによる入力制御が簡潔で、処理の流れが非常に追いやすいです。特に配列を使わずに分散を求めるため、入力のたびに「データの2乗の和(v)」を計算し、最後に「(2乗の平均) - (平均の2乗)」の公式を見事に一行のコードへ落とし込めている点は、論理的で大変素晴らしい実装です。

2. コメントの書き方について：
現状でもシンプルで読みやすいですが、分散を計算しているprintfの前に「// 分散 = (2乗の平均) - (平均の2乗)」といった数式の意図を示すコメントを添えると、第三者にとってさらに親切で完璧なコードになります。素晴らしい出来です！
*/

/*

下記は間違えて一桁の数字を分割して計算するために用いました。空白で開けて入力することは知らなかったです。
#include <stdio.h>
int sum(int n,int i){
    int sum=0;
    while(i>0){
        sum+=(n%10);
        i--;
        n/=10;
    }
    return sum;
}

double mean(int n,int i){
    int s;
    s=sum(n,i);
    return (double)s/(i);
}

double V(int n,int i){
    int m;

    m=mean(n,i);
    double v;
    v=0;
    int j=i;
    while(i>0){
        v+=(n%10-m)*(n%10-m);
        printf("%lf\n",v);
        n/=10;
        i--;
    }
    v=v/j;
    return v;
}

int main(){
    int n;
    scanf("%d",&n);
    if(n==0){
        return 0;
    }
    int i=0;
    int m=n;
    while(n>0){
        if(n==0){
            return 0;
        }
        i++;
        n/=10;
    }
    int s=0;
    s=sum(m,i);
    printf("合計は%d\n平均は%lf\n分散は%lf\n",s,mean(m,i),V(m,i));
    return 0;
}

*/