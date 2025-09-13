class Node:
    def __init__(self,data):
        self.data = data
        self.next = None
        self.previous = None

class Linklist:
    def __init__(self):
        self.head = None
        self.tail = None

    def isEmpty(self):
        return self.head == None

    def append(self,data):
        n = Node(data) #n=new node
        if self.isEmpty():
            self.head = self.tail = n
        else:
            n.previous = self.tail
            self.tail.next = n
            self.tail = n
    
    # def reverse(self):
    #     s=""
    #     cur = self.tail 
    #     while cur != None:
    #         s += str(cur.data) +" "
    #         cur = cur.previous
    #     print (s)

    # def reverse2(self):
    #     new_head = None
    #     while self.head!= None:
    #         cur = self.head #5 #6
    #         self.head = self.head.next #6 7 8 9 #7 8 9
    #         cur.next = new_head #ตัดสายจาก5=1ย้ายลุกศรไปอีกฝั่ง #5
    #         new_head = cur #5 #6 5
    #         # print(new_head.data)
    #         print(self.process(new_head,self.head))

    #     #self.head = new_head

    # def process(self,newhead,notreverse):
    #     print("Process")
    #     s=""
    #     cur = newhead
    #     while cur!=None:
    #         s += str(cur.data)+" -> "
    #         cur = cur.next #6

    #     cur = notreverse
    #     while cur != None:
    #         s += str(cur.data)+" -> "
    #         cur = cur.next
    #     return s.strip(" -> ")

    def reverse3(self):
        print("Process")
        end = None
        while end != self.head:
            cur = self.head
            new_next = None
            new_pre = None
            first = 1
            #print(end)
            while cur.next != end:
                new_next = cur.next #6
                cur.next = new_next.next #5ชี้7
                new_next.next = cur # 6ชี้5

                # if temp:
                #     temp.previous = cur

                if first :
                    first=0
                    self.head=new_next # 6
                else:
                    
                    new_pre.next=new_next #Noneชี้6 #

                new_pre=new_next 

                #self.head = self.head.next
                #new_head = new_prev.previous
            #print(self.process(new_prev,self.head))
                print(self.process(self.head))
                #cur = new_next
            end = cur

    def process(self,new_prev):
        #print("Process")
        s=""

        cur = new_prev
        while cur!=None:
            s += str(cur.data)+" -> "
            cur = cur.next 

        return s.strip(" -> ")
    # def __str__(self):
    #     s=""
    #     cur = self.head 
    #     while cur != None:
    #         s += str(cur.data) + " "
    #         cur = cur.next
    #     return s
    
     
l = Linklist()

inp = input("input : ").split()

for i in inp:
    l.append(i)

print("Original")
print(l.process(l.head))
print()
l.reverse3()
print()
print("Reverse")
print(l.process(l.head))
#print(l.reverse())