def parsetree(s: str) -> str:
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
    
    TODO: recognize subject(phrase), verb(phrase) and object(phrase) to 
    generate multiple mytreeW3.
    TODO: make parsetree(str) for chunk.py, splitting on ']'
    TODO: make treeparse(str) for converting parsetrees back to sentence 
    structure, eventually chunk structure.
    """
    mytree = ""
    words = s.split(' ')
    extraS = []
    mytreeT = ""
    mytreeW1 = ""
    mytreeR = ""
    mytreeW2 = ""
    for i in range(len(words)):
        if words[i]!=" ":
            mytreeW1 += "+"
            for j in range(len(words[i])):
                if "." not in words[i]:
                    mytreeW1 += " "
    mytreeR += "\n"
    for i in range(len(words)):
        if words[i]!=" ":
            mytreeW2 += "+"
            for j in range(len(words[i])):
                if "." not in words[i] and "," not in words[i]
                and "." not in words[i] and "." not in words[i]
                and "." not in words[i] and "." not in words[i]:#.,;:!?
                    mytreeW2 += "-"
    for i in range(len(mytreeW2)+1):
        if mytreeW2[i-1]=="+":
            extraS.append(i)
        else:
            extraS.append(0)
    for i in range(len(mytreeW2)+1):
        if extraS[i]==i:
            mytreeT = ""
            for j in range(extraS[i]-1):
                mytreeT += " "
            if extraS[i]!=0 and extraS[i]!=1:
                break
        elif extraS[i]!=0 and extraS[i]!=1:
            break
    mytreeT += "+"
    mytree = mytreeT + mytreeR + mytreeW2 + mytreeR + mytreeW1
    return mytree

if __name__ == '__main__':
    mystr1 = "This is a sentence."
    mystr2 = "This is aaa sentence."
    mystr3 = "Thisssss isssss a sentence."
    mystr4 = "A sentence is this."
    print(parsetree(mystr1))
    print(mystr1)
    print(parsetree(mystr4))
    print(mystr4)