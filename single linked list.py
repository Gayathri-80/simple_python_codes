class Node:
    def __init__(self,d):
        self.data=d
        self.next=None
root=None
def insertstart(root,d):
        a=Node(d)
        if(root==None):
            root=a
        else:
            a.next=root
            root=a
        return root
def display(root):
        p=root
        while(p!=None):
            print(p.data)
            p=p.next
while(1):
    ch=int(input("enter choice:"))
    if ch==1:
        root=insertstart(root,int(input("enter the data:")))
    elif ch==2:
        display(root)
    elif ch==12:
        break


