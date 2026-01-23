##write a pgm to find the squareroot of a given number if the number doesnt have the square root then print the floor of the value##
a=int(input())
i=1
ans=0
while(i*i<a):
    ans=i
    i+=1
print(ans)
    
