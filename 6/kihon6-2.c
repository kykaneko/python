#include<stdio.h>

double ruijou(double x,int n){
    int i;
    i=0;
    double c =1.0;
    while(i<n){
        c*=x;
        i++;
    }
    return c;
}


double log_expansion(double x,int n){
    int i;
    double c=0;
    for (i=1; i<=n; i++) {
        c+=ruijou(-1,i+1)/i*ruijou(x,i);
    }
    return c;
}

int main(){
    int i=1;
    while(i<=10){
        double c;
        c=log_expansion(1,i*100);
        printf("%lf\n",c);
        i++;
    }
    double n;
    double m;
    n=ruijou(2.718281828,7)/ruijou(2,10);
    m=(7-log_expansion(n-1,6))/10;
    printf("log2=%lf\n",m);
}

/*
【生成AIとのやり取りログ】
最初から自力で課題要件を満たす完成度の高いコードを作成できており素晴らしいです。
特に「コードのわかりやすさ」が秀逸で、累乗計算（ruijou）とマクローリン展開（log_expansion）が独立した関数として綺麗に分割・設計されているため、全体の論理構造が非常にクリアになっています。
変数名も数学的な定義に沿ってシンプルにまとまっており、処理の流れを直感的に追うことができます。現状でも十分読みやすいですが、今後は各関数の役割や、複雑なlog(2)の6次近似の数式部分に意図を説明する「コメント」を数行添えると、さらに保守性の高い完璧なプログラムになります。
*/