def parsetree_phrase(s: str) -> str:
    """
    Generate a parse tree above a sentence.
    
    Desired output:
         +
    +----+--+
    +    +  +-+ #mytreeW3
    +    +  + +
    This is a sentence.
    
               +
    +----------+--+
    +-+        +  + #mytreeW3
    + +        +  +
    A sentence is this.
    
    TODO: let mytreeW3 be handled by parsetree_phrase_chunk.py.
    """
    mytree = ""
    words = s.split(' ')
    treeSpaces = []
    mytreeT = ""
    mytreeW1 = ""
    treeNewlines = ""
    mytreeW2 = ""
    for i in range(len(words)):
        if words[i]!=" ":
            mytreeW1 += "+"
            for j in range(len(words[i])):
                if "." not in words[i]:
                    mytreeW1 += " "
    treeNewlines += "\n"
    for i in range(len(words)):
        if words[i]!=" ":
            mytreeW2 += "+"
            for j in range(len(words[i])):
                if ("." not in words[i] and "," not in words[i] 
                and ";" not in words[i] and ":" not in words[i] 
                and "!" not in words[i] and "?" not in words[i]):
                    mytreeW2 += "-"
    for i in range(len(mytreeW2)+1):
        if mytreeW2[i-1]=="+":
            treeSpaces.append(i)
        else:
            treeSpaces.append(0)
    for i in range(len(mytreeW2)+1):
        if treeSpaces[i]==i:
            mytreeT = ""
            for j in range(treeSpaces[i]-1):
                mytreeT += " "
            if treeSpaces[i]!=0 and treeSpaces[i]!=1:
                break
        elif treeSpaces[i]!=0 and treeSpaces[i]!=1:
            break
    mytreeT += "+"
    mytree = mytreeT + treeNewlines + mytreeW2 + treeNewlines + mytreeW1
    return mytree

if __name__ == '__main__':
    mystr1 = "This is a sentence."
    mystr2 = "This is aaa sentence."
    mystr3 = "Thisssss isssss a sentence."
    mystr4 = "A sentence is this."
    print(parsetree_phrase(mystr1))
    print(mystr1)
    print(parsetree_phrase(mystr4))
    print(mystr4)