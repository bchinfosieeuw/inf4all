def parsetree(s: str) -> str:
    """
    Generate a parse tree above a sentence.
    
    Desired output:
         +
    +----+--+
    +    +  +-+ #mytreeW3
    +    +  + +
    This is a sentence.
    
    TODO: recognize subject, verb and object to generate mytreeW3.
    """
    mytree = ""
    words = s.split(' ')
    extraS = []
    mytreeS = ""#TOBE determined for placing top + only above + of mytreeW2 somewhere in the middle.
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
    print(extraS)
    for i in range(len(mytreeW2)+1):
        if extraS[i]==i:
            print(extraS[i])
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
    mystr = "This is aaa sentence."#aaa aaaa aaaaa
    print(parsetree(mystr))
    print(mystr)
    mystr = "Thisjes isser aaaaaa sentence."#aaa aaaa aaaaa
    print(parsetree(mystr))
    print(mystr)