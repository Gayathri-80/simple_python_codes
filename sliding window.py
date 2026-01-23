a=[45,42,80,90,75,88,96,12,13]
i=0
s=0
k=3
m=0
p=0
for j in range(0,len(a)):
    if(j-i+1<k):
        s=s+a[j]
    elif(j-i+1==k):
        s=s+a[j]
        m=s
        p=i
        print(s)
    elif(j-i+1>k):
        s=s+a[j]
        s=s-a[i]
        i=i+1
        print(s)
        if(s>m):
            m=s
            p=i
print(f"max sum:",m)
print(m,a[p:p+k])
        
