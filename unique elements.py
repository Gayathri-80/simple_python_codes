###write a pgm to print all the window which contains unique elements##
##i/p:abcabdefaabdfgh
##o/p:abc,bca,cabdef,bdefa,abdfgh
s= input()
d= {}
i = 0
ans=[]
for j in range(0,len(s)):
    if s[j] not in d:
        d[s[j]]=1
    else:
        ans.append(s[i:j])
        while(s[i]!=s[j]):
            d.pop(s[i])
            i=i+1
        i=i+1
ans.append(s[i:j+1])
print(ans)
print("max:",max(ans))
print("min:",min(ans))
m=len(ans)/2
print(ans[m+1])

        
