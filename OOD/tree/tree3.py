class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
    
    def __str__(self):
        return str(self.data)

class BST:
    
    def __init__(self):
        self.root = None

    def insert(self, data):
        self.root = BST._insert(self.root,data)
        return self.root
    
    def _insert(root,data):
        if root is None:
            return Node(data)
        else:
            if data < root.data :
                root.left = BST._insert(root.left,data)
            elif data > root.data:
                root.right = BST._insert(root.right,data)
        return root
            
    def printTree(self, node, level = 0):
        if node != None:
            self.printTree(node.right, level + 1)
            print('     ' * level, node)
            self.printTree(node.left, level + 1)
    
    def sumtree(self, node):
        if node is None:
            return 0
        return node.data + self.sumtree(node.left)+self.sumtree(node.right)

    # def compareandchange(self,data,num):
    #     if data > num:
    #         data = data*num
    #     self.root = BST._insert(self.root,data)
    #     return self.root

    def updatetree(self,node,num):
        if node is None:
            return
        
        self.updatetree(node.left,num)

        if node.data > num:
            node.data = node.data*num

        self.updatetree(node.right,num)

T = BST()
print("**Sum of tree**")
inp,num = input('Enter input : ').split("/")
num = int(num)
inp = [int(i) for i in inp.split()]

# noduplicate = set(inp)
# noduplist = list(noduplicate)
# print(noduplist)

sumall = 0
print()
print("Tree before:")

for i in inp:
    root = T.insert(i)
T.printTree(root)
print(f"Sum of all nodes = {T.sumtree(T.root)}")
print()
print("Tree after:")
# #T.printsum(root)
# T.root = None
# for i in inp:
#     root = T.compareandchange(i,num)
    #root = T.insert(T.compareandchange(i,num))
T.updatetree(T.root,num)
T.printTree(root)
print(f"Sum of all nodes = {T.sumtree(T.root)}")
