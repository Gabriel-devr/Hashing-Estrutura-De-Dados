from metodos import hashFunction,insertWord,consult,alphabeticalOrder,average,insertWordSilent,printPreOrder,NTABHASH

hashTable = [None]*NTABHASH

while True:
    command = input()

    if (command == 'i'):
        word = input()
        index = hashFunction(word)
        hashTable[index]=insertWord(hashTable[index], word)
    
    if (command == 'c'):
        word = input()
        index = hashFunction(word)
        consult(hashTable[index], word)
    
    if (command == 'o'):
        words = []
        for i in range(NTABHASH):
            if (hashTable[i]):
                alphabeticalOrder(hashTable[i], words)
        if not words:
            print('lista vazia')
        else:
            words.sort()
            print('palavras em ordem:')
            for word in words:
                print(word)
    
    if (command == 'a'):
        index = int(input())
        if(0<=index <NTABHASH):
            root = hashTable[index]
            if (root is None):
                print(f'arvore vazia')
            else:
                total, totalSum = average(root,1)
                ave = totalSum/total
                print(f'media de comparacoes na arvore {index}: {ave}')
            
    if (command == 'g'):
        totalNode = 0
        totalSumAll = 0

        for i in range(NTABHASH):
            if (hashTable[i]):
                qtd, sumr = average(hashTable[i],1)
                totalNode += qtd
                totalSumAll += sumr
        if (totalNode == 0):
            print('base vazia')
        else:
            ave = totalSumAll/totalNode
            print(f'media de comparacoes geral: {ave}')
    
    if (command == 'u'):
        allWords = []
        for i in range(NTABHASH):
            if (hashTable[i]):
                alphabeticalOrder(hashTable[i], allWords)
        if not allWords:
            print(f'base vazia')
        else:
            tempRoot = None
            for word in allWords:
                tempRoot = insertWordSilent(tempRoot, word)
            qtd, sumr = average(tempRoot,1)

            ave = sumr/qtd

            print(f'media de comparacoes em uma unica arvore: {ave}')
    
    if (command == 'p'):
        index = int(input())
        if (0<=index<NTABHASH):
            if (hashTable[index] is None):
                print(f'arvore vazia')
            else:
                printPreOrder(hashTable[index])

    if (command == 'e'):
        break