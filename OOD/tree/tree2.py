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
            if data < root.data:
                root.left = BST._insert(root.left,data)
            elif data > root.data:
                root.right = BST._insert(root.right,data)
            return root
        
    def chanksumpath(self,node,target):
        if node is None:
            return False
        
        if node.left is None and node.right is None:
            return target == node.data
        
        return (self.chanksumpath(node.left,target - node.data) or self.chanksumpath(node.right,target - node.data))
    
    def printTree(self, node, level = 0):
        if node != None:
            self.printTree(node.right, level + 1)
            print('     ' * level, node)
            self.printTree(node.left, level + 1)

    # def inorder(self):
    #     BST._inorder(self.root)
    # def _inorder(root):
    #     if root is not None:
    #         BST._inorder(root.left())
    #         print(root,end =" ")
    #         BST._inorder(root.right())

    def inorder(self,node,listkeep):
        if node:
            #print("boo")
            self.inorder(node.left,listkeep)
            listkeep.append(node.data)
            self.inorder(node.right,listkeep)

T = BST()
inp,inp2 = input("Enter the values to insert into BST and target sum : ").split("/")
target = int(inp2)
inp = [int(i) for i in inp.split()]
for i in inp:
    root = T.insert(i)
#T.printTree(root)

inorderlist = []
T.inorder(T.root,inorderlist)

print(f"Inorder Traversal of BST :"," ".join(map(str,inorderlist)))
print(f"Path with sum {target} exists : {T.chanksumpath(T.root,target)}")