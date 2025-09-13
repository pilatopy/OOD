class Stack:
    def __init__(self,list_items = None):
        if list_items == None:
            self.items = []
        else:
            self.items = list_items

    def push(self,i):
        self.items.append(i)

    def is_empty(self):
        return len(self.items) == 0

    def peek(self):
        if not self.is_empty():
            return self.items[-1]
        else:
            return None
    def pop(self):
        return self.items.pop()
    def clear(self):
        self.items.clear()


s = Stack()
l = []
inp = input("Enter Input : ").split(",")
x = list(map(str,inp))
value =0


for item in x:
    if item.startswith("A") :
        value = item[2:]
        s.push(value)
        l.append(value)
        l = list(map(int, l))

    if item.startswith("S"):
        new_l = []
        if len(l) > 0:   
            for item2 in l:
                if item2 % 2 == 0:
                    newhight = item2 - 1
                    if newhight < 1:
                        newhight = 1
                        #print(item2)
                else:
                    newhight = item2 + 2
                        #print(item2)
                new_l.append(newhight)    
                    # l.clear()
                    # l.append(item2)
                    #print(value)
            l = new_l
        #print(k)
        #print(s.items)
        


    # if item.startswith("B"):
    #     last_tree = s.peek()
    #     if last_tree is not None:
    #         last_tree = s.pop()
    #         lastlast_tree = s.peek()
    #     while last_tree >= lastlast_tree and not s.is_empty():
    #         s.pop()

    #     s.push(last_tree)
    #     num = len(s.items)

    if item.startswith("B"):
        s.clear()
        if not l:
            print(0)
            continue

        for tree_hight in l:
            while not s.is_empty() and tree_hight >= s.peek():
                s.pop()
            s.push(tree_hight)
        
        num = len(s.items)
        print(num)



#print(s.items)