class Queue:
    def __init__(self):
        self.items = []
    def enQueue(self,i):
        self.items.append(i)
    def deQueue(self):
        return self.items.pop(0)
    def is_empty(self):
        return len(self.items) == 0
    
    def peek(self):
        if not self.is_empty():
            return self.items[0]
        else:
            return None

q = Queue()

inp1,inp2 = input("Enter people and time : ").split()
word = list(inp1)
time = int(inp2)
line1 = []
line2 = []

for item in word:
    q.enQueue(item)

k=0
j=0
p = True
#currentQ = q.deQueue()
# line1.append(currentQ)
# print(line1)

for i in range(time):
    currentQ = None
    if not q.is_empty() :
        currentQ = q.deQueue()
    #print(len(line1))
    # if ((i+1)-1)%3==0 and len(line1) > 0 and ((i+1)-1) != 0:
    #     del line1[0] 
    # if ((i+1)-1)%2==0 and len(line2) > 0 and ((i+1)-1) != 0:
    #     del line2[0] 
    #print(p)
    if (k%3)==0 and k!=0:
        del line1[0] 

    if (j%2)==0 and len(line2) > 0 and k!= 0:
        del line2[0]
        # if p == True:
        #     j += 1
        j += 1
        

    #print(len(line1))
    if len(line1) < 5:
        k += 1
        line1.append(currentQ)
        if currentQ is None:
            del line1[-1]
        
    else :
        line2.append(currentQ)
        
        #p = not p
        j += 1
        k += 1
        if currentQ is None:
            del line2[-1]
            j += 1



        
    print(f"{i+1} {q.items} {line1} {line2}")
#print(line1)
