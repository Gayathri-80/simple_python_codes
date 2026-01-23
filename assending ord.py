##write a pgm to find the missing elemnet in the array where elements are arranged in assending order
##i/p:1,3,4,5
##o/p:2
##i/p:2,3,4,5
##o/p:1
##i/p:1,2,3,4
##o/p:no missing element
##linear search technique
"""a=list(map(int,input().split(',')))
f=0
for i in range(0,len(a)):
       if(a[i]!=(i+1)):
           print(i+1)
           break
if(f==0):
    print("missing element is not present")"""
## binary search technique
a=list(map(int,input().split(',')))
ans=-1
l=0
h=len(a)-1
if(a[0]!=-1):
    print(1)
else:
    while(l<=h):
        mid=(l+h)//2
        if(a[mid]-mid==1):
            l=mid+1
        else:
            ans=mid+1
            h=mid-1



