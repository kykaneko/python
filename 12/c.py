import math

def gcd(x,y):
    if(y==0):
        return x
    return gcd(y,x%y)

class Yuurisuu():
    def __init__(self,bunsi,bunbo):
        self.bunsi=bunsi
        self.bunbo=bunbo
        self.yakubun()
    def yakubun(self):
        if(self.bunbo!=0 and self.bunsi!=0):
            g=gcd(self.bunsi,self.bunbo)
            self.bunsi//=g
            self.bunbo//=g
        if(self.bunbo<0):
            self.bunbo*=-1
            self.bunsi*=-1
    def __str__(self):
        return "{}/{}".format(self.bunsi,self.bunbo)
    def __mul__(self,other):
        r=self.bunsi*other.bunsi
        s=self.bunbo*other.bunbo
        return Yuurisuu(r,s)
    def __add__(self,other):
        if(self.bunbo==0 or other.bunbo==0 ):
            if(self.bunsi==0):
                return Yuurisuu(other.bunsi,other.bunbo)
            elif(other.bunsi==0):
                return Yuurisuu(self.bunsi,self.bunbo)
            else:
                return Yuurisuu(0,0)
        elif(self.bunbo==other.bunbo):
            r=self.bunsi+other.bunsi
            s=self.bunbo
            return Yuurisuu(r,s)
        else:
            r=self.bunsi*other.bunbo+other.bunsi*self.bunbo
            s=self.bunbo*other.bunbo
            return Yuurisuu(r,s)
    def __sub__(self,other):
        if(self.bunbo==0 or other.bunbo==0 ):
            if(self.bunsi==0):
                return Yuurisuu(-other.bunsi,other.bunbo)
            elif(other.bunsi==0):
                return Yuurisuu(self.bunsi,self.bunbo)
            else:
                return Yuurisuu(0,0)
        elif(self.bunbo==other.bunbo):
            r=self.bunsi-other.bunsi
            s=self.bunbo
            return Yuurisuu(r,s)
        else:
            r=self.bunsi*other.bunbo-other.bunsi*self.bunbo
            s=self.bunbo*other.bunbo
            return Yuurisuu(r,s)


arc=[] #['0/0', '1/1', '0/0', '-1/3', '0/0', '1/5', '0/0', '-1/7', '0/0', '1/9', '0/0']
for i in range(11):
    if(i==0):
        arc.append(Yuurisuu(0,0))
    elif(i>0):
        if(i%2==1):
            if(i%4==1): 
                arc.append(Yuurisuu(1,i))
            else:
                arc.append(Yuurisuu(-1,i))
        else:
            arc.append(Yuurisuu(0,0))

cosh=[] #['1/1', '0/0', '1/2', '0/0', '1/24', '0/0', '1/720', '0/0', '1/40320', '0/0', '1/3628800']
for i in range(11):
    if(i==0):
        cosh.append(Yuurisuu(1,1))
    elif(i%2==0):
        cosh.append(Yuurisuu(1,math.factorial(i)))
    else:
        cosh.append(Yuurisuu(0,0))
print(str(arc[0]))
print(str(cosh[0]))

print(str(arc[0]-cosh[0]))