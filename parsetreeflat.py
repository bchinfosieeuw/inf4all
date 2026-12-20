def parsetreeflat(s: str) -> str:
    """
    Generate a parse tree above a sentence.
    """
    mytree = ""
    words = s.split(' ')
    mytreeS = ""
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
    topmiddle = len(mytreeW2)//2
    for i in range(topmiddle):
        mytreeT += " "
    breakbool = False
    for i in range(topmiddle):
        if mytreeW1[len(mytreeT)]=="-":
            mytreeS += " "
            for j in range(topmiddle):
                if mytreeW1[j]=="+":
                    mytreeS += " "
                    breakbool = True
                    break
            if breakbool==True:
                break
    print(len(mytreeS)+1)
    mytreeT += mytreeS + "+"
    mytree = mytreeT + mytreeR + mytreeW2 + mytreeR + mytreeW1
    return mytree

mystr = "This is a sentence."
print(parsetreeflat(mystr))
print(mystr)
mystr = "This is aaaa sentence."
print(parsetreeflat(mystr))
print(mystr)