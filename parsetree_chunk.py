def chunk(lst: list[object], n: int) -> list[objects]:
    """
    Place chucks of length n in a new list of lists.
    
    >>> chunk([0, 1, 2, 3], 1)
    [[0], [1], [2], [3]]
    
    >>> chunk([1, 0, 3, 4, 5], 4)
    [[1, 0, 3, 4]]
    
    >>> chunk([1, 0, 0, 4, 5], 5)
    [[1, 0, 0, 4, 5]]
    
    >>> chunk([0], 1)
    [[0]]
    
    >>> chunk([0, 1, 2, 3], 2)
    [[0, 1], [2, 3]]
    
    >>> chunk([0, 1, 2, 3], 5)
    [[0, 1, 2, 3]]
    """
    templist = []
    newlist = []
    j = 0
    for i in range(len(lst)):
        if i < n+j:
            templist.append(lst[i])
        if len(templist)==n:
            newlist.append(templist)
            i += n-1
            templist = []
            j += n+1
        elif i==j+1:
            newlist.append(templist)
        if n <= len(lst):
            j+=1
    return newlist
    
def parsetree_chunk(s: str) -> str:
    """
    Generate a parse tree above a chunk structure.
    
    Desired output:
           +
    +------+----+
    +      +    +
    [This],[is],[a sentence with phrase.]
    
                            +
    +-----------------------+----+
    +                       +    +
    [A phrase of sentence.],[is],[this.]
    
    TODO: recognize double opening [[ and closing ]]; only within [] parsetree_chunk
    applies
    TODO: recognize subject(phrase), verb(phrase) and object(phrase) to 
    chunk these phrases.
    TODO: combine parsetree_phrase(str) and parsetree_chunk(str) into gentree(str): 
    within a chunk, parsetree_phrase(str) must be used to separate chunks within []
    TODO: make parsetree(str) for converting gentrees back to sentence 
    and chunk structure.
    """
    mytree = ""
    mys = ""
    if not(s[-1]==']' and s[-2]=='.'):
        mys = (s.replace('.]', '%]').replace(',]', '%]').replace(';]', '%]')
        .replace(':]', '%]').replace('!]', '%]').replace('?]', '%]').replace('],', ']%'))
    else:
        mys = (s.replace('.]', '%]').replace(',]', '%]').replace(';]', '%]')
        .replace(':]', '%]').replace('!]', '%]').replace('?]', '%]').replace('],', ']%'))
        mys[-1].replace(']', '')
        mys[-2].replace('%', '')
        mys[-3].replace('%', '')
        mys += "."
        print(mys)
    chunks = mys.split('%')
    treeSpaces = []
    treeRoot = ""
    treeChunk1 = ""
    treeNewlines = ""
    treeChunk2 = ""
    for i in range(len(chunks)):
        if chunks[i]!=" ":
            treeChunk1 += "+"
            for j in range(len(chunks[i])):
                if "." not in chunks[i]:
                    treeChunk1 += " "
    treeNewlines += "\n"
    for i in range(len(chunks)):
        if chunks[i]!=" ":
            treeChunk2 += "+"
            for j in range(len(chunks[i])):
                if ("." not in chunks[i] and "," not in chunks[i] 
                and ";" not in chunks[i] and ":" not in chunks[i] 
                and "!" not in chunks[i] and "?" not in chunks[i]):
                    treeChunk2 += "-"
    for i in range(len(treeChunk2)+1):
        if treeChunk2[i-1]=="+":
            treeSpaces.append(i)
        else:
            treeSpaces.append(0)
    for i in range(len(treeChunk2)+1):
        if treeSpaces[i]==i:
            treeRoot = ""
            for j in range(treeSpaces[i]-1):
                treeRoot += " "
            if treeSpaces[i]!=0 and treeSpaces[i]!=1:
                break
        elif treeSpaces[i]!=0 and treeSpaces[i]!=1:
            break
    treeRoot += "+"
    mytree = treeRoot + treeNewlines + treeChunk2 + treeNewlines + treeChunk1
    return mytree

if __name__ == '__main__':
    sentence = "This is a sentence with phrase."
    str2 = sentence.split(' ')
    str2a1 = str(chunk(str2, 1))
    str2b1 = str(chunk(str2, 5))
    str2a2 = str2a1.replace("'", "")
    str2b2 = str2b1.replace("'", "")
    inputstr2a = str2a2 + str2b2
    inputstr2b = inputstr2a.replace("], ", "],").replace("]][[", "],[")
    print(inputstr2b)
    mystr1 = "[This],[is],[a sentence with phrase,]"
    mystr2 = inputstr2b#must be "[[This],[is],[a sentence with phrase.]]"
    mystr3 = "[A phrase of sentence],[is],[this.]"
    mystr4 = "[[A phrase of sentence],[is],[this.]]"
    sentence = "This is a sentence with phrase."
    print(parsetree_chunk(mystr2))
    print(mystr2)
    print(parsetree_chunk(mystr3))
    print(mystr3)