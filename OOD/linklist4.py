class Node:
    def __init__(self,data):
        self.data = data
        self.next = None
        self.prevoius = None
class Linklist:
    def __init__(self):
        self.head = None
        self.tail = None

    def isEmpty(self):
        return self.head == None
    
    def append(self,i):
        n = Node(i)
        if self.isEmpty():
            self.head = self.tail = n
        else:
            n.prevoius = self.tail
            self.tail.next = n
            self.tail = n
            #print("boo")

    def pop(self,i):
        if i == 0:
            while self.head:
                cur = self.head
                self.head = cur.next
                if cur :
                    cur.prevoius = None
                return cur.data

    def compareC(self,hpfood):
        incompleate = False
        Q = 0
        s2 = []
        cur = self.head
        if cur:
            if cur.data.startswith("W"):
                while hpfood > 0:
                    hpfood -= 2
                    antname = self.pop(0)
                    if antname:
                        s2.append(antname)
                    else:
                        hpfood = 0
                        incompleate = True
                        
                        #s2.append("Empty")
                print("Food carrying mission : ",end="")
                for item in s2:
                    print(item,end=" ")
                print()
                if incompleate :
                    print("The food load is incomplete!")
                    print("Queen is angry! ! !")
                    Q += 1
                

            elif cur.data.startswith("A"):
                while hpfood > 0:
                    hpfood -= 5
                    antname = self.pop(0)
                    s2.append(antname)
                print("Food carrying mission : ",end="")
                for item in s2:
                    print(item,end=" ")
        else:
            print("Food carrying mission : Empty")
            print("The food load is incomplete!")
            print("Queen is angry! ! !")
            Q += 1
        #print(Q)
        


    def __str__(self):
        s=""
        cur = self.head
        while cur:
            s += str(cur.data)+" "
            cur = cur.next
        return s
    

l=Linklist()

num,order = input("Enter input : ").split("/")
order= list(order.split(","))

worker,army = num.split()
worker = int(worker)
army = int(army)
for i in range(worker):
    l.append(f"W{i+1}")
for i in range(army):
    l.append(f"A{i+1}")
print(f"Current Ant List: {l}")
print()

for item in order:
    if item.startswith("C") :
        hpfood = item[2:]
        hpfood = int(hpfood)
        l.compareC(hpfood)
    #elif item.startswith("F"):


#print(l)