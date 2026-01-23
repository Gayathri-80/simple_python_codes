###write a pgm to print the largest window which contains distinct elements###
##i/p: aabbcbbdefaab
##o/p: bde
s= input()
k = 3
d= {}
i = 0
m=0
p=-1
for j in range(0,len(s)):
    if(s[j] in d):
       d[s[j]]=d[s[j]]+1
    else:
        d[s[j]]=1
    if(j - i + 1) == k:
        m=len(d)
        p=i
    elif(j-i+1)>k:
        d[s[i]]-=1
        if(d[s[i]]==0):
            d.pop(s[i])
        i=i+1
        if(len(d)>m):
             m=len(d)
             p=i
print(s[p:p+k])
            
        
        
        
    
    
