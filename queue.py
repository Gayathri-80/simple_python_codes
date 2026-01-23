list=[]
while(True):
    ch=int(input("emter the choice:"))
    if(ch==1):
        print("enter the elements:")
        list.append(int(input()))
    elif(ch==2):
        if(len(a)>0):
                a.pop(0)
    elif(ch==3):
        if(len(a)>0):
            print(a[0])
    elif(ch==4):
        if(len(a)==0):
            print("empty")
        else:
            print("not empty")
    elif(ch==5):
        for i in range(0,len(list)):
            print(list[i])
    elif(ch==6):
        break
    
