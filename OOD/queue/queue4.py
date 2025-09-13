class Stack:
    def __init__(self,):
        self.items = []

    def push(self, i):
        self.items.append(i)

    def is_empty(self):
        return len(self.items) == 0

    def pop(self):
        return self.items.pop() if not self.is_empty() else None
    
    def peek(self):
        return self.items[-1] if not self.is_empty() else None
    
        
s = Stack()
s2 = Stack()

class Queue:
    def __init__(self):
        self.items = []

    def enqueue(self, i):
        self.items.append(i)

    def is_empty(self):
        return len(self.items) == 0    

    def dequeue(self):
        return self.items.pop(0) if not self.is_empty() else None
    
    def pop(self):
        return self.items.pop(-1) 
    
    def peek(self):
        return self.items[0] if not self.is_empty() else None
    
q1 = Queue()
q2 = Queue()
q3 = Queue()
q4 = Queue()

innp = input("Enter Commands: ").replace(" ", "")
innp = innp.split(",")
x = list(map(str, innp))


card = [2, 3, 4, 5, 6, 7, 8, 9, 10, "J","Q", "K", "A"]
instance = []

invelid = True
k = True

def print_cart(deck):
    print("| " + " | ".join(map(str,deck))+ " | ")
    

if q1.is_empty(): 
    for itemMain in card:
        q1.enqueue(itemMain)
    print("\n-------------------- Original Deck -------------------")

    print_cart(q1.items)
    print()


for item in x:
    if item.startswith("O"):
        value1 = item[1:]
        #print ("--------------- Reverse Overhand Shuffle -------------")
        if int(value1) < 1:
            print("-------------------- Invalid Number ------------------")
            print()
        else:
            instance = []
            reversed_instance = []
            for i in range(int(value1)):
                put = q1.dequeue()
                instance.append(put)
            reversed_instance = instance[::-1]
            for item2 in reversed_instance:
                q1.enqueue(item2)
            print ("--------------- Reverse Overhand Shuffle -------------")
            print_cart(q1.items)
            print()
        

    
    elif item.startswith("R"):
        print ("------------------- Riffle Shuffle -------------------")
        value2 = item[1:]
        for i in range(int(value2)):
            #print(q1.items)
            for j in range(7):
                q2.enqueue(q1.dequeue())
            # print(q2.items)
            # print(q1.items)
            while not q1.is_empty() or not q2.is_empty():
                if q2.peek() != None:
                    q3.enqueue(q2.dequeue())
                if q1.peek() != None:
                    q3.enqueue(q1.dequeue())
            q1.items = q3.items.copy()
            q3.items.clear()
            q2.items.clear()
            print_cart(q1.items)
        print()

    elif item.startswith("H"):
        value = item[1:]
        if int(value) < 1 or int(value) > 13:
            print("-------------------- Invalid Number ------------------")
            print()
        else:
            s.items = q1.items.copy()
            q4.items = q1.items.copy()
            q1.items.clear()
            for j in range(int(value),0,-1):
                for i in range(j):
                    if s.peek()!= None:
                        s2.push(s.pop())
                #print(s2.items)
                while not s2.is_empty():
                    q1.enqueue(s2.pop())
            if not s.is_empty():
                for item7 in s.items: 
                    q1.enqueue(item7)
                s2.items.clear()
            if q1.items == q4.items:
                print("-------------------- Invalid Number ------------------")
                print()
            else:

                print("-------------- Decreasing Hindu Shuffle --------------")
                print_cart(q1.items)
                print()
              
#print(q.items)


#print(instance)