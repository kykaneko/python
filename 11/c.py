import random

l=['1','0','0','0']
random.shuffle(l)
if(l[0]== '1'):
    t=random.randint(1,3)
    l.pop(t)
else:
    t=random.randint(1,3)
    while(l[t]=='1'):
        t=random.randint(1,3)
    l.pop(t)

print(l[0])