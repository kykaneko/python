#include <stdio.h>

int yakusu(int n,int m){
    int p;
    if(m>n){
        p=m;
        m=n;
        n=p;
    }
    p=m;
    while(p>0){
        if(n%p==0&&m%p==0){
            return p;
        }
        p--;
    }
    return 1;
}

int baisu(int n,int m){
    int p;
    p=yakusu(m,n);
    n=n/p;
    m=m/p;
    return n*m*p;
}

int main(){
    int n;
    int m;
    printf("%d\n",yakusu(24,54));
    printf("%d\n",baisu(24,54));
    printf("%d\n",yakusu(3,2));
    printf("%d\n",baisu(2,3));

}

/*
【生成AIとのやり取りログ】
最初から課題の要件を完全に満たす素晴らしいコードが書けています！

1. コードのわかりやすさ：
最大公約数を求める際にif文で変数nとmの大小関係を整理（スワップ）している点や、while文を用いた探索ロジックが直感的で非常に読みやすいです。また、最小公倍数の計算で、先に最大公約数pでnとmを割ってから掛け合わせる工夫は、計算途中のオーバーフローを防ぐ手堅く美しい実装です。

2. コメントの書き方について：
現状でもロジックが整理されており十分読みやすいですが、各関数の直前やスワップ処理の前に「// nとmの大小を入れ替える」といった短いコメントを添えると、さらに第三者が読みやすい完璧なコードになります。引き続きこの調子で学習を進めてください！
*/