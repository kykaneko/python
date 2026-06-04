#include <stdio.h>


double ruijou(double x,int n){
    int i;
    i=0;
    double c =1;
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

float sin_expansion(double x,double n){

    double c=0;
    double i=1;
    while(n>=2*i){
        c+=ruijou((-1),i-1)*(ruijou(x,2*i-1))/kaijou(2*i-1);
        i++;
    }
    return c;
}

float cos_expansion(double x,double n){

    double c=0;
    double i=0;
    while(n>=2*i){
        c+=ruijou((-1),i)*(ruijou(x,2*i))/kaijou(2*i);
        i++;
    }
    return c;
}



int main(void){
    int j;
    for (j=1;j<=10;j++){
        int i;
        for(i=1;i<=5;i++){
            printf("x=%f,n=%dのときにsin_expansion(x,n)の2乗とcos_expansion(x,n)の2乗の和は%lf\n",j*0.5,i*2,ruijou(sin_expansion(j*0.5,i*2),2)+ruijou(cos_expansion(j*0.5,i*2),2));
        }
    }
    return 0;
}



/*
課題6-1 生成AI利用ログ
[新しく理解した点]
マクローリン展開においてsinは奇数次、cosは偶数次の項のみを用い、項番号の偶奇で符号を反転させる必要がある点。また、計算精度保持のため関数の戻り値はfloatではなくdouble型に統一すべき点。
[ユーザが努力した点]
math.h使用禁止の条件下で累乗・階乗関数を自作し、二重ループ構造でx10通り×n5通りの計50パターンを網羅的に出力するプログラムを設計・実装した。
[生成AIの間違い指摘]
初期段階でAIが提示したcos_expansionがsinと同一ロジックだった誤りや、符号計算の指数設定ミスを指摘し、次数取得処理と符号反転ロジックを修正させた。
*/

