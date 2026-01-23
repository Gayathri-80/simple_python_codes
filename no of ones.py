##write the pgm to find the count of ones in a binary array which is stored in desending order
##i/p:1,1,1,1,1,0,0,0,0
##o/p:5
a=list(map(int,input().split(',')))
l=0
h=len(a)-1
ans=-1
while(l<=h):
    mid=(l+h)//2
    if(a[mid]==1):
        ans=mid
        l=mid+1
    else:
        h=mid-1
print(ans+1)
    
        




