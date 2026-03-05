class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
def printList(newnode):
        temp=newnode
        while temp:
            print(temp.data,end="->")
            temp=temp.next
        print("None")
def length_of_list(newnode):
        temp=newnode
        count=0
        while temp:
            count+=1
            temp=temp.next
        return count
newnode=Node(10)
newnode1=Node(20)
newnode2=Node(30)

newnode.next=newnode1
newnode1.next=newnode2
printList(newnode=newnode)
print(length_of_list(newnode))