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
            if(mem[i]==-1):
                k+=1
            i+=1
        
    elif(n==0):
        mem.append(0)
        i=0
        k=0
        while(len(mem)>i):
            if(mem[i]==-1):
                k+=1
            i+=1
        
    elif(n==-2):
        mem.append(-2)
        i=0
        k=0
        while(len(mem)>i):
            if(mem[i]==-2):
                j+=1
            i+=1
        
        print(f"{j}")
        print(f"バースト率{(j)/(i)*100}")
    else:
        mem.append(-1)
        i=0
        k=0
        while(len(mem)>i):
            if(mem[i]==-1):
                k+=1
            i+=1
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
        if(card[i]=='A' ):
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
        if(p>16):
            break
        else:
            continue
    return (p)


mem=[]
i=0
for i in range(30000):

    a=[]
    a.append(r())
    a.append(r())

    while(cal(a)<=16):#勝率は17が出ても引く時43.7,16の時45.1、15の時45,7、14の時45.8,50.12
        a.append(r())
    else:
        if(cal(a)>21):
            mem=memory(-2,mem)
        
