NTABHASH = 11   
class Node:
    def __init__(self,x):
        self.data=x
        self.left=None
        self.right=None

def hashFunction(word):
    sum = 0
    for char in word:
        sum+=(ord(char)-96)
    return sum%NTABHASH 

def insertWord(root,word):
    if (root is None):
        print(f'palavra inserida: {word}')
        return Node(word)

    if (word == root.data):
        print(f'palavra existente: {word}')
        return root

    if(word < root.data):
        root.left = insertWord(root.left, word)    
    else:
        root.right = insertWord(root.right, word)
    return root

def insertWordSilent(root, word):
    if root is None:
        return Node(word)
    if word == root.data:
        return root
    if word < root.data:
        root.left = insertWordSilent(root.left, word)
    else:
        root.right = insertWordSilent(root.right, word)
    return root

def consult( root,word):
    if(root is None):
        print(f'palavra inexistente: {word}')
        return

    if(word == root.data):
        print(f'palavra existente: {word}')
        return
    
    if (word<root.data):
        consult(root.left,word)
    else:
        consult(root.right,word)

def alphabeticalOrder(root, list):
    if (root):
        alphabeticalOrder(root.left, list)
        list.append(root.data)
        alphabeticalOrder(root.right, list)

def average(root, level):
    if(root is None):
        return 0,0
    
    comp = level

    left, sumLeft = average(root.left, level+1)
    right, sumRight = average(root.right, level+1)

    total = 1 + left + right
    totalSum = comp + sumLeft + sumRight
    
    return total, totalSum

def printPreOrder(root):
    if (root):
        leftValue = 'nil'
        if (root.left):
            leftValue = root.left.data
        rightValue = 'nil'
        if (root.right):
            rightValue = root.right.data
        print(f'palavra: {root.data} fesq: {leftValue} fdir: {rightValue}')

        printPreOrder(root.left)
        printPreOrder(root.right)