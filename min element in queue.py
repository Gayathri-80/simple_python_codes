a=[70,74,106,86,108,68,50,90,93,93,93,93]
k=3
q=[]
i=0
for j in range(0,len(a)):
    while(len(q)>0 and a[j]<q[-1]):
        q.pop(-1)
    q.append(a[j])
    if(j-i+1==k):
        print(q[0],end=' ')
    elif(j-i+1>k):
        if(a[i]==q[0]):
            q.pop(0)
        i=i+1
        print(q[0])
                         
