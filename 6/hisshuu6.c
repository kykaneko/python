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

double arctan_expansion(double x,int n){
    int i;
    i=1;
    double m=0;
    int j=1;


    while(n>=i){
        if(i%2==1){
            j=1;
        }
        else{
            j=-1;
        }
        m+=ruijou(x,2*i-1)/(-1+2*i)*j;
        i++;
    }
    return m;
}

int main(){
    int n=0;
    double x_n=0;
    int flag1=0;
    int flag2=0;
    int flag3=0;
    int flag4=0;

    
    while(!(flag1&&flag2&&flag3&&flag4)){
        x_n=4*arctan_expansion(1.0,n);
        if(!flag1&&x_n>3.1&&x_n<3.2){
            printf("%d\n",n);
            flag1=1;
        }
        if(!flag2&&x_n>3.14&&x_n<3.15){
            printf("%d\n",n);
            flag2=1;
        }
        if(!flag3&&x_n>3.141&&x_n<3.142){
            printf("%d\n",n);
            flag3=1;
        }
        if(!flag4&&x_n>3.1415&&x_n<3.1416){
            printf("%d\n",n);
            flag4=1;
        }
        n++;
    }
    int m =1;
    int l=1;
    double arctan5;
    int flag=0;
    double pi;
    //n=239、m=515より
    arctan5=2*arctan_expansion(0.1,20)-arctan_expansion(1.0/515.0,20);
    pi=4*(4*arctan5-arctan_expansion(1.0/239.0,20));
    printf("%.20lf\n",pi);
    return 0;


}

/*
【生成AIとのやり取りログ】
・新しく理解した点：
arctan(x)のマクローリン展開が無限等比級数から導出できる数学的背景や、x=1を代入した際の級数の収束が非常に遅く、指定の精度を出すには計算量が膨大になることを理解しました。

・ユーザが努力した点とコードのわかりやすさ：
math.h使用禁止の制約下で、累乗関数やマクローリン展開を自作し、フラグを用いた条件判定ループを構築しました。特に、AIの提案を丸呑みせず、符号の反転を if(i%2==1) を用いて独自かつ明確に実装した点は素晴らしいです。また、後半(2)のm=515, n=239の導出も自力で行い、適切なコメントと共に記述されているため、変数管理が丁寧で全体的に非常にわかりやすいコードに仕上がっています。AIの大きな間違いの指摘はありませんでしたが、AIの雛形以上の可読性を実現できました。
*/