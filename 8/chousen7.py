import random

def r():
    card=['A',2,3,4,5,6,7,8,9,10,10,10,10]
    a=random.choice(card)
    return a

def memory(n,mem):
    j=0
    k=0
    if(n==1):
        mem.append(1)
        i=0
        k=0
        while(len(mem)>i):
            if(mem[i]==1):
                j+=1
            if(mem[i]==-1):
                k+=1
            i+=1
        
        print(f"{j}勝{i-j-k}敗{k}引き分け")
    elif(n==0):
        mem.append(0)
        i=0
        k=0
        while(len(mem)>i):
            if(mem[i]==1):
                j+=1
            if(mem[i]==-1):
                k+=1
            i+=1
        
        print(f"{j}勝{i-j-k}敗{k}引き分け")
    else:
        mem.append(-1)
        i=0
        k=0
        while(len(mem)>i):
            if(mem[i]==1):
                j+=1
            if(mem[i]==-1):
                k+=1
            i+=1
        
        print(f"{j}勝{i-j-k}敗{k}引き分け")
    return mem


def cal(card):
    p=0
    i=0
    flag=0
    while(i<len(card)):
        if(card[i]=='A' and flag==0):
            flag=1
            j=i
        i+=1
    i=0    
    while(i<len(card)):
        if(card[i]=='A' and i==j):
            p+=11
            i+=1
        elif(card[i]=='A'):
            p+=1
            i+=1  
        else:
            p+=card[i]
            i+=1
    if(flag==1 and p>21):
        p-=10
        i+=1
    return (p)


def dylar():
    dylar1=[]
    p=0
    while(1):
        dylar1.append(r())
        p=cal(dylar1)
        if(p>17):
            break
        else:
            continue
    return (p)


mem=[]
while(1):
    n=int(input('[0:end、1:start]'))
    if(n==0):
        break
    else:
        a=[]
        a.append(r())
        a.append(r())
        print(f"{a},合計{cal(a)}")
        while(1):
            if(cal(a)<=21 and n==1):
                m=int(input('[1:Hit、2:Stand]'))
                n=m
                if(m==1 and cal(a)<=21):
                    a.append(r())
                    print(f"{a},合計{cal(a)}")
            else:
                print('you=',cal(a))
                if(cal(a)>21):
                    print('you lose')
                    mem=memory(0,mem)
                else: 
                    d=dylar()
                    print('dylar=',d)
                    if(d>21):
                        print('you win!')
                        mem=memory(1,mem)
                    else:
                        if(cal(a)>d):
                            print('you win!')
                            mem=memory(1,mem)
                        elif(cal(a)==d):
                            print('draw!')
                            mem=memory(-1,mem)
                        else:
                            print('you lose')
                            mem=memory(0,mem)
                break

