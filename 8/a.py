def cal(card):
    p=0
    i=len(card)-1
    while(i>=0):
        if(card[i]=='A'):
            flag=1
            j=i
        i-=1
    i=0    
    while(i<len(card)):
        
            
        if(card[i]=='A'):
            p+=11
            i+=1      
        else:
            p+=card[i]
            i+=1
    if(flag==1 and p>21):
        p-=10
        i+=1
    return (p)

card=[ 4,2,'A' ]
print(cal(card))