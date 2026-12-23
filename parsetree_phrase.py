def parsetree_analysis(s: str) -> None:
    print(parsetree_phrase(s))
    print(s)

def parsetree_phrase(s: str) -> str:
    """
    Generate a parse tree above a sentence.
    
    Desired output:
         +
    +----+--+
    +    +  +-+ #treeWord3
    +    +  + +
    A sentence with phrase.
    
      +
    +--------+--+
    +-+      +  + #treeWord3
    + +      +  +
    A phrase of sentence.
    
    TODO: let treeWord3 be handled by parsetree_phrase.py.
    """
    mytree = ""
    words = s.split(' ')
    treeSpaces = []
    treeRoot = ""
    treeWord1 = ""
    treeNewlines = ""
    treeWord2 = ""
    for i in range(len(words)):
        if words[i]!=" ":
            treeWord1 += "+"
            for j in range(len(words[i])):
                if "." not in words[i]:
                    treeWord1 += " "
    treeNewlines += "\n"
    for i in range(len(words)):
        if words[i]!=" ":
            treeWord2 += "+"
            for j in range(len(words[i])):
                if ("." not in words[i] and "," not in words[i] 
                and ";" not in words[i] and ":" not in words[i] 
                and "!" not in words[i] and "?" not in words[i]):
                    treeWord2 += "-"
    for i in range(len(treeWord2)+1):
        if treeWord2[i-1]=="+":
            treeSpaces.append(i)
        else:
            treeSpaces.append(0)
    for i in range(len(treeWord2)+1):
        if treeSpaces[i]==i:
            treeRoot = ""
            for j in range(treeSpaces[i]-1):
                treeRoot += " "
            if treeSpaces[i]!=0 and treeSpaces[i]!=1:
                break
        elif treeSpaces[i]!=0 and treeSpaces[i]!=1:
            break
    treeRoot += "+"
    mytree = treeRoot + treeNewlines + treeWord2 + treeNewlines + treeWord1
    return mytree

if __name__ == '__main__':
    mystr1 = "A sentence with phrase."
    mystr2 = "A sentence wiith phrase."
    mystr3 = "A sentenceeee with phrase."
    mystr4 = "A phrase of sentence."
    print(parsetree_phrase(mystr1))
    print(mystr1)
    print(parsetree_phrase(mystr4))
    print(mystr4)
    parsetree_analysis(mystr1)