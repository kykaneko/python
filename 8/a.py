import random

def r():
    card=['A',2,3,4,5,6,7,8,9,10,10,10,10]
    a=random.choice(card)
    return a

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

print(dylar())