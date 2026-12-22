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
    +----------+------+
    +-+        +      + #mytreeW3
    + +        +      +
    A sentence isssss this.
    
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
                if "." not in words[i]:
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
    mystr = "This is a sentence."
    print(parsetree(mystr))
    print(mystr)
    mystr = "This is aaa sentence."
    print(parsetree(mystr))
    print(mystr)
    mystr = "Thisssss isssss a sentence."
    print(parsetree(mystr))
    print(mystr)
    mystr = "A sentence isssss this."
    print(parsetree(mystr))
    print(mystr)