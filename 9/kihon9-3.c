#include<stdio.h>
#include<math.h>
double v_s(int n);

double v_t(int n){
    if(n==0){
        return 4;
    }
    return 2*(v_s(n)/v_t(n-1))/(1+(v_s(n)/v_t(n-1)))*v_t(n-1);
}

double v_s(int n){
    if(n==0){
        return 2;
    }

    return (sqrt(v_s(n-1)*v_t(n-1)));
}

int main(){
    for(int i=0;i<=12;i++){
        printf("%d\n",i);
        printf("v_s=%lf\n",v_s(i));
        printf("v_t=%lf\n",v_t(i));
    }
}

/*
 * [生成AIとのやりとりログ]
 * 新しく理解した点：相互再帰を使う場合、呼び出される関数の前方宣言が
 * 必要であることを学んだ。v_tがv_sを呼ぶ構造では、v_sの定義が後にあ
 * っても前方宣言があればコンパイラが認識できる。またdouble型を使わな
 * いと整数除算になり精度が失われること、sqrt()にはmath.hが必要なこと
 * も確認した。
 * ユーザが努力した点：生成AIの指摘を参考にしつつ、前方宣言の配置や
 * sqrt()の挿入、型の修正を自分でコードに反映した。v_t内でv_s(n)を一
 * 度計算してから式に使う構造も自力で整理した。
 * 生成AIの間違いを指摘できた点：今回は明確な誤りは見当たらなかった。
 * ただし最初に提示されたコードの問題点（int型・sqrt抜け・前方宣言なし）
 * を自分で理解した上で修正できた点は評価できる。
 */
