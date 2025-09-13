class Node:

    def __init__(self,value=None,next=None):

        self.value = value

        self.next = next


class LinkList:

    def __init__(self):

        self.head = None
        self.tail = None


    def appendHead(self,value):

        node = Node(value,self.head)

        self.head = node

    def isEmpty(self):
        return self.head == None
    
    def appendLast(self,value):

        if self.head is None:

            self.appendHead(value)

            return

        #CODE HERE

    def append(self,data):
        n = Node(data) #n=new node
        if self.isEmpty():
            self.head = self.tail = n
        else:
            self.tail.next = n
            self.tail = n

    def removeLast(self):
        if self.isEmpty():
            print("Error!!!")
            return
    # ถ้ามี node เดียว
        if self.head == self.tail:
            self.head = self.tail = None
            #print("Error!!!")
            return
               
        cur = self.head
        while cur.next != self.tail :
            cur = cur.next
        cur.next = None
        self.tail = cur

    def rename(self, newName):
        n = Node(newName)
        if self.isEmpty():
            print("Error!!!")
            return
        
        if self.head == self.tail:
            self.head = self.tail = n
            return
        
        cur = self.head
        while cur.next != self.tail:
            cur = cur.next
        cur.next = n
        self.tail = cur
        #CODE HERE


    def printList(self):
        if self.isEmpty():
            print("Linklist is empty!")
            return
    
        
        current = self.head
        while current:
            print(current.value, end=" -> " if current.next else "\n")
            current = current.next
        
        #CODE HERE

    def printListWithNoDuplicate(self):
        if self.isEmpty():
            print("Linklist is empty!")
            return
        
        seen = set()           # เก็บค่าที่เจอแล้ว
        current = self.head
        first2 = False
        while current:
            if current.value not in seen :
                seen.add(current.value)
                # print(current.value, end=" -> " if current.next else "\n")
                if first2 :
                    print(" -> ",end="")
                print(current.value,end="")
                first2 = True
            current = current.next

    def convertToLinkList(self,ls):
        for item in ls:
            self.append(item)
        
    #CODE HERE

    

myLinkList = LinkList()

print("*** My Favourite Keynote ***")

inputl = input("Enter Input / List of operation : ").split('/')

listSong = [ele for ele in inputl[0].strip().split(' ')]

operations = [ele for ele in inputl[1].strip().split(", ")]


#print(listSong)

myLinkList.convertToLinkList(listSong)

myLinkList.printList()

for item in operations :
    if item.startswith("A"):
        data = item[2:]
        myLinkList.append(data)
    if item.startswith("D"):
        #print("hee")
        myLinkList.removeLast()
    if item.startswith("R"):
        data2 = item[2:]
        myLinkList.rename(data2)

myLinkList.printList()


myLinkList.printListWithNoDuplicate()