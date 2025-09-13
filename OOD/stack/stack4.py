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
    def pop(self):
        return self.items.pop()
        
s = Stack()

print("*****Big leg on the right side*****")

inp = input("Enter input: ").split()
input = list(map(int, inp))

output = []
for j in range(len(input)):
    output.append(-1)
index = "p"
#print(output)

for i in range(len(input)):
    current_index = i
    current_value = input[i]
    s.push(current_index)
    print("Stack push",(i),"index of",(current_value))
    if i != len(input) - 1:
        compare_index = i+1
        campare_value = input[i+1]
        while current_value < campare_value and not s.is_empty():
            index = s.pop()
            print(f"input[{compare_index}]({campare_value}) is greater than input[top of stack]({input[index]})")
            print("Stack pop")
            output[index] = campare_value
            if index != "p":
                print(f"Output: {output}")
print(f"Output: {output}")
        #print(campare_value)
#print (s.items)
