##2.binary search
##it is used only on sorted array
##time complexity is o(log2 n)
## mid value==(start+end)/2 or m=l+(h-l)/2
##i/p:
a=list(map(int,input().split(',')))
k=int(input())
ind=-1
l=0
h=len(a)-1
while(l<=h):
    mid=(l+h)//2
    if(a[mid]<k):
        h=mid-1
    elif(a[mid]>k):
        l=mid+1
    elif(a[mid]==k):
        print(f"{k} is found at {ind}")
        ind=mid
        break
if(ind==-1):
    print("key not found")
else:
    print(f"{k} is found at {ind}")
    

    
    
