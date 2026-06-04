import random

def r():
    card=['A',2,3,4,5,6,7,8,9,10,10,10,10]
    a=random.choice(card)


def dylar():
    card=['A',2,3,4,5,6,7,8,9,10,10,10,10]
    dylar1=[]
    p=0
    while(1):
        a=random.choice(card)
        i=0
        flag=0
        while(i<len(dylar1)):
            if(dylar1[i]=='A' and p>21):
                flag=1
                j=i
            i+=1
        if(a=='A'):
            p+=11
            dylar1.append('A')        
        elif(flag==1):
            p-=10
            dylar1[j]=1
        elif(p>17 and flag==0):
            break
        else:
            p+=a
            dylar1.append(a)
    return (p)
        

    return a
while(1):
    game=1
    n=input('[0:終わり、1:Hit、2:Stand]=')
    if(n==0):
        break
    else:
        a=[]
        p=0
        while(n==2 or p>21):
            
        print()

        
    
