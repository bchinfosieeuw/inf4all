def parsetreeflat(s: str) -> str:
    """
    Generate a parse tree above a sentence.
    """
    mytree = ""
    words = s.split(' ')
    #print(words)
    mytree1 = []
    mytreestr = ""
    for i in range(len(words)):
        if words[1]!=" ":
            mytree1.append("H")
            #print("hallo")
    for i in range(len(mytree1)):
        mytreestr
    return mytreestr

mystr = "This is a sentence."
print(parsetreeflat(mystr))
print(mystr)