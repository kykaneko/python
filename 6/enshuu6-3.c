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

double kaijou(double n){
    double c=1;
    while(n>0){
        c*=(n);
        n--;
    }
    return c;
}

double log_expansion(double x,int n){
    int i;
    double c=0;
    for (i=1;i<=n;i++){
        c+=ruijou(-1,i+1)/i*ruijou(x,i);
    }
    return c;
}

double e(){
    int i=2;
    double c=2;
    while (i<=10){
        c+=1/kaijou(i);
        i++;
    }
    return c;
}

int main(){
    printf("%lf\n",e());
    double a;
    printf("e=%lf\n",(e()));
    
    a=log_expansion(ruijou((e()),3)/20-1,10);
    printf("2log2+log5=%lf\n",3-a);
    printf("7log2-3log5=%lf\n",log_expansion(0.024,10));
    printf("13log2=%lf\n",3*(3-a)+log_expansion(0.024,10));
    printf("log2=%lf\n",((3*(3-a)+log_expansion(0.024,10)))/13);
    printf("log3=%lf\n",log_expansion(3/e()-1,10)+1);
    double log2=(3*(3-a)+log_expansion(0.024,10))/13;
    printf("log5=%lf\n",(7*(log2)-log_expansion(0.024,10))/3);
}

/*
【新しく理解した点】log(x+1)のテイラー展開が|x|≦0.1で収束すること、eの値を用いてlog(2),log(3),log(5)を間接的に計算できること。
【ユーザが努力した点】math.h不使用で累乗・階乗関数を自作し、log_expansionで級数展開を実装。eも10項まで正確に計算。
【コードのわかりやすさ】関数分割が適切で役割明確。main関数の計算過程も丁寧な出力で検証容易。変数名も意味が伝わりやすい。
*/