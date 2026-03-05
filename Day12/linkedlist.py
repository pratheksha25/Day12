class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
newnode=Node(10)
newnode1=Node(20)
newnode2=Node(30)

newnode.next=newnode1
newnode1.next=newnode2

temp=newnode
while temp:
    print(temp.data,end="->")
    temp=temp.next
print()


