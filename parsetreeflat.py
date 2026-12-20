def parsetreeflat(s: str) -> str:
    """
    Generate a parse tree above a sentence.
    """
    mytree = ""
    words = s.split(' ')
    mytree1 = ""
    if words[0]==".":
        for i in range(len(words)):
            if words[i]!=" ":
                mytree1 += "+"
                for j in range(len(words[i])):
                    mytree1 += "-"
    return mytree1

mystr = "This is a sentence."
print(parsetreeflat(mystr))
print(mystr)