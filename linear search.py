                      ##searching techniques##
#1.linear search
#write a pgm to implement linear search
#1i/p:10,15,35,40,88,6,3,1
#key:200
#o/p:key not present
#2i/p:10,15,35,40,88,6,3,1
#key:88
#o/p:key present
a=list(map(int,input().split(',')))
key=int(input())
ind=-1
for i in range(0,len(a)):
       if(a[i]==key):
           ind=i
           break
if(ind==-1):
    print("key is not present")
else:
    print(f"{key} is present at {ind}")
