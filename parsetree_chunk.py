def parsetree_analysis(s: str) -> None:
    print(parsetree_chunk(s))
    print(s)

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
    mys = (s.replace('.]', '%]').replace(',]', '%]').replace(';]', '%]')
    .replace(':]', '%]').replace('!]', '%]').replace('?]', '%]').replace('],', ']%'))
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
    sentence = "This is a sentence with phrase."#must be "[[This],[is],[a sentence with phrase.]]"
    #sentence = "This is a phrase of a sentence."
    mystr = sentence.split(' ')
    strchA1 = chunk(mystr, 1)
    strchB1 = chunk(mystr, 1)
    strchB2 = strchB1[3] + strchB1[4] + strchB1[5]
    if strchA1[3]==strchB1[3] and strchA1[4]==strchB1[4] and strchA1[5]==strchB1[5]:
        strchA1[3] = strchB2#print(111)
    #strchA2 = strchA1[3]
    strchA2 = [strchB1[0]] + [strchB1[1]] + [strchB1[2]] + [strchA1[3]]
    strA1 = str(strchA2)
    #strB1 = str(strchB2)
    strA2 = strA1.replace("'", "")
    #strB2 = strB1.replace("'", "")
    inputstrA = strA2# + strB2
    inputstrB = inputstrA.replace("], ", "],").replace("]][[", "],[")
    parsetree_analysis(inputstrB)