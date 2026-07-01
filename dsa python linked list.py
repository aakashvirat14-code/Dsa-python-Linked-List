#DAY 3
#Linked List(1--->2--->3)

#1 create node
class node:
    def __init__(self,data):
        self.data=data
        self.next=None
        
first=node(10)
second=node(20)
third=node(30)

first.next=second
second.next=third

#2nd traverse
temp=first
while temp:
    print(temp.data)
    temp=temp.next
    
# 3rd count nodes

class node:
    def __init__(self,data):
        self.data=data
        self.next=None
        
first=node(10)
second=node(20)
third=node(30)

first.next=second
second.next=third
count=0
#2nd traverse
temp=first
while temp:
    print(temp.data)
    count+=1
    temp=temp.next
print("count of nodes:",count)

#4 insert new node at top

class node:
    def __init__(self,data):
        self.data=data
        self.next=None
        
first=node(10)
second=node(20)
third=node(30)

first.next=second
second.next=third
#adding new node at top 
new_node=node(1)
new_node.next=first
first=new_node

temp=first
while temp:
    print(temp.data)
    temp=temp.next
 
#5 insert new node at end
class node:
    def __init__(self,data):
        self.data=data
        self.next=None
        
first=node(10)
second=node(20)
third=node(30)

first.next=second
second.next=third

new_node=node(40)

temp=first
while temp.next:
    temp=temp.next
temp.next=new_node

temp=first
while temp:
    print(temp.data)
    temp=temp.next
    
#6 delete a node

class node:
    def __init__(self,data):
        self.data=data
        self.next=None
        
first=node(10)
second=node(20)
third=node(30)
fourth=node(40)
#delete 3rd node
first.next=second
second.next=fourth

temp=first
while temp:
    print(temp.data)
    temp=temp.next
    
#7 search element
class node:
    def __init__(self,data):
        self.data=data
        self.next=None
        
first=node(10)
second=node(20)
third=node(30)

first.next=second
second.next=third

#searching 20
key =20
position=1

temp=first
while temp: 
    if temp.data == key:
       position+=1
       print("found",key,position)
       break
    temp=temp.next
        
else:
   print("not found")
        
#8th reverse linked list
class node:
    def __init__(self,data):
        self.data=data
        self.next=None
        
first=node(10)
second=node(20)
third=node(30)

first.next=second
second.next=third

#rev
prev=None
curr=first
while curr:
    nxt=curr.next
    curr.next=prev
    prev=curr
    curr=nxt

temp=prev   
while temp:
    print(temp.data)
    temp=temp.next

#9 search middle element
class node:
    def __init__(self,data):
        self.data=data
        self.next=None
        
first=node(10)
second=node(20)
third=node(30)

first.next=second
second.next=third

#finding middle node
slow=first
fast=first

while fast and fast.next:
    slow=slow.next
    fast=fast.next.next
print("middle element",slow.data)

#loop detection
class node:
    def __init__(self,data):
        self.data=data
        self.next=None
        
first=node(10)
second=node(20)
third=node(30)

first.next=second
second.next=third
#new loop
first.next=first

slow=first
fast=first

while fast and fast.next:
    slow=slow.next
    fast=fast.next.next
    if slow==fast:
        print("loop detected")
        break
else:
    print("no loop")

#11 check palindrome
class node:
    def __init__(self,data):
        self.data=data
        self.next=None
f=node(10)
s=node(20)
t=node(10)
f.next=s
s.next=t

temp = f
x=(f.data,s.data,t.data)
print(x)
while temp:
    if x == x[::-1]:
        print("pali")
        break
    print(temp.data)
    temp=temp.next
else:
    print("not pali")
    
#12 remove dup
class node:
    def __init__(self,data):
        self.data=data
        self.next=None
f=node(10)
s=node(20)
t=node(10)
f.next=s
s.next=t

u=[]
temp = f

while temp:
    if temp.data not in u:
        u.append(temp.data)
    temp=temp.next
print(u)

#13 find max element
class node:
    def __init__(self,data):
        self.data=data
        self.next=None
f=node(10)
s=node(20)
t=node(10)
f.next=s
s.next=t

temp=f
maxx=temp.data


while temp:
    if temp.data > maxx:
        maxx=temp.data
    temp=temp.next
print(maxx)

#14 merge two linked list
class node:
    def __init__(self,data):
        self.data=data
        self.next=None
#node 1
f=node(10)
s=node(20)
t=node(100)
f.next=s
s.next=t
#node 2
x=node(60)
y=node(50)
z=node(100)
x.next=y
y.next=z
m=[]
temp=f
while temp:
    if temp.data not in m:
        m.append(temp.data)
    temp=temp.next
temp=x
while temp:
    if temp.data not in m:
        m.append(temp.data)
    temp=temp.next
m.sort()
print(m)

#15 merge two linked list with dup

class node:
    def __init__(self,data):
        self.data=data
        self.next=None
#node 1
f=node(10)
s=node(20)
t=node(100)
f.next=s
s.next=t
#node 2
x=node(60)
y=node(50)
z=node(100)
x.next=y
y.next=z
m=[]
temp=f
while temp:
    m.append(temp.data)
    temp=temp.next
temp=x
while temp:
    m.append(temp.data)
    temp=temp.next
m.sort()
print(m)
      