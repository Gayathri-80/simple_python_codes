class nodigits:
    def count(self,n):
        c=0
        while(n!=0):
           r=n%10
           q=n//10
           c+=1
           n=q
class sumdigits:
    def sum(self,n):
        s=0
        while(n!=0):
           r=n%10
           q=n//10
           s+=r
           n=q
class superspy(nodigits,sumdigits):
    def check(self,n):
        x=self.count(n)
        y=self.sum(n)
        if(x==y):
            print("yes")
        else:
            print("no")
sp=superspy()
sp.check(int(input()))
