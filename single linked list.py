## creating the node strcture ##
class Node:
    def __init__(self,d):
        self.data=d
        self.next=None
root=None
##insert at the starting##
def insertstart(root,d):
        a=Node(d)
        if(root==None):
            root=a
        else:
            a.next=root
            root=a
        return root
##inserting at the end##
def insertend(root,d):
    b=Node(d)
    if(root==None):
        root=b
    else:
        p=root
        while(True):
            if(p.next==None):
                p.next=b
                break
            else:
                 p=p.next
    return root
##inserting in a particular position ##
def insertpos(root,pos,d):
    a=Node(d)
    if(root==None or pos==1):
        a.next=root
        root=a
    else:
        p=root
        c=1
        while(c<pos-1 and p.next!=None):
            p=p.next
            c=c+1
        a.next=p.next
        p.next=a
    return root
##deleting at the starting ##
def deletestart(root):
    if(root==None):
        print("no nodes to delete")
    else:
        p=root
        root=root.next
        p.next=None
    return root
##deleting at the end ##
def deleteend(root):
    if(root==None):
        print("empty")
    elif(root.next==None):
        root=None
    else:
        p=root
        while(p.next.next!=None):
            p=p.next
        p.next=None
    return root
## count the length##
def length(root):
    count=0
    if(root==None):
        print("empty")
    else:
        p=root
        while(p!=None):
            p=p.next
            count+=1
        print(f"LENGHT:{count}")
## search the key ##
def search(root,key):
    p=root
    while(p!=None):
        if(p.data==key):
            return 'present'
        else:
            p=p.next
    return 'not present'
## dispalying the data##
def display(root):
        p=root
        while(p!=None):
            print(p.data)
            p=p.next
while(1):
    ch=int(input("enter choice:"))
    if ch==1:
        root=insertstart(root,int(input("enter the  insertion data:(start)")))
    elif ch==2:
        display(root)
    elif ch==3:
        root=insertend(root,int(input("enter the insertion data:(end)")))
    elif ch==4:
        root=deletestart(root)
    elif ch==5:
        root=deleteend(root)
    elif ch==6:
        length(root)
    elif ch==7:
        root=insertpos(root,int(input("enter the pos:")),int(input("Enter the data:")))
    elif ch==10:
        break


