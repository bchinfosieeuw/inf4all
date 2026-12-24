"""
Wie de computer bedient,
zo zeggen wij beiden,
is een goede vriend,
om de wereld te leiden.
"""

"""
#Grammar Natural Languages:
S -> S+S | T
T -> TT | U
U -> V* | V
V -> a | b | \lambda | \emptyset | (S)
"""

def parsetree_prep(s: str) -> str:
    mystr = s.split(' ')
    strchA1 = chunk(mystr, 5)
    strchB1 = chunk(mystr, 1)
    strchB2 = strchB1[2] + strchB1[3] + strchB1[4] + strchB1[5]#(*)
    strchA1 = str(strchB2).replace(", ", " ").replace("'", "")
    strA1 = str(strchA1)
    strA2 = strA1.replace("'", "")
    strchA2 = str([strchB1[0]] + [strchB1[1]] + [strA2]).replace("'", "")
    inputstrA = str(strchA2)
    inputstrB = inputstrA.replace("], ", "],")
    return inputstrB
    
def parsetree_analysis(s: str) -> None:
    print(parsetree_chunk(s))
    print(s)

def chunk(lst: list[object], n: int) -> list[objects]:
    """
    Place chucks of length n in a new list of lists.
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
    +----------------------+----+
    +                      +    +
    [A phrase of sentence],[is],[this.]
    
    TODO: recognize double opening [[ and closing ]]; only within [] parsetree_chunk
    applies
    TODO: recognize subject(phrase), verb(phrase) and object(phrase) at (*) to 
    chunk these phrases, by means of grammar.
    TODO: combine parsetree_phrase(str) and parsetree_chunk(str) into gentree(str): 
    within a chunk, parsetree_phrase(str) must be used to separate chunks within []
    TODO: make parsetree(str) for converting gentrees back to sentence 
    and chunk structure.
    """
    mytree = ""
    mys = (s.replace('.]', '%]').replace(',]', '%]').replace(';]', '%]')
    .replace(':]', '%]').replace('!]', '%]').replace('?]', '%]').replace('],', ']%'))
    chunks = mys.split('%')
    chunks0 = ""
    treeSpaces = []
    treeRoot = ""
    treeChunk1 = ""
    treeNewlines = ""
    treeChunk2 = ""
    i = 0
    for c in chunks[0]:
        if i > 0:
            chunks0 += c
        i += 1
        #print(mys[i])
    chunks[0] = chunks0
    #print(chunks[0])
    for i in chunks0[0]:
        treeChunk1 += " "
        treeChunk2 += " "
    for i in range(len(chunks)):
        if chunks[i]!=" " and "]" in chunks[i]:
            treeChunk1 += "+"
            for j in range(len(chunks[i])):
                treeChunk1 += " "
    treeNewlines += "\n"
    for i in range(len(chunks)-1):
        if chunks[i]!=" ":
            treeChunk2 += "+"
            for j in range(len(chunks[i])):
                if "]" in chunks[i]:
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
    #sentence = "A phrase of sentence is this."
    inputstrB = parsetree_prep(sentence)
    parsetree_analysis(inputstrB)