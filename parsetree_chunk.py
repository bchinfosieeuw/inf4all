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
    
    TODO: interpunction for chunk
    TODO: make string from list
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
    chunks = s.split(',')
    treeSpaces = []
    treeRoot = ""
    treeChunk1 = ""
    treeNewlines = ""
    treeChunk2 = ""
    for i in range(len(chunks)):
        if chunks[i]!=" ":
            treeChunk1 += "+"
            for j in range(len(chunks[i])):
                if ("." not in chunks[i] and "," not in chunks[i] 
                and ";" not in chunks[i] and ":" not in chunks[i] 
                and "!" not in chunks[i] and "?" not in chunks[i]):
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
    mystr1 = "[This],[is],[a sentence with phrase.]"
    mystr2 = "[[This],[is],[a sentence with phrase,]]"
    mystr3 = "[A phrase of sentence],[is],[this.]"
    mystr4 = "[[A phrase of sentence],[is],[this.]]"
    print(parsetree_chunk(mystr2))
    print(mystr2)
    print(parsetree_chunk(mystr3))
    print(mystr3)