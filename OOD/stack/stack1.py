class Stack:
    def __init__(self,list = None):
        if  list == None :
            self.items = []
        else:
            self.items = list
    def push(self,i):
        self.items.append(i)
    def pop(self):
        return self.items.pop()
    def is_empty(self):
        return len(self.items)==0
    def peek(self):
        if not self.is_empty():
            return self.items[-1]
        else:
            return None
        

print("***Always 5 or 10***")
inp = (input("Enter Input : ").split())
num  = list(map(int,inp))

s = Stack()


for item in num :
    if not s.is_empty():
        top_st = s.peek()
        if ((item + top_st)== 10) or (abs(item - top_st)== 10):
            s.push(item)
        elif ((item + top_st)== 5) or (abs(item - top_st)== 5):
            s.push(item)
    else:
        s.push(item)

print("Output :",end=" ")
ans = " ".join(str(x) for x in s.items)
print(ans)
  

