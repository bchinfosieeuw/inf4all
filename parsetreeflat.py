def parsetreeflat(s: list) -> str:
    """
    Generate a parse tree above a sentence.
    """
    mytree = ""
    words = s.split(' ')
    #print(words)
    mytree1 = ["+"]
    for i in range(len(words)):
        if words[1]!=" ":
            mytree1.append("H")
            #print("hallo")
    return mytree

mystr = "This is a sentence."
print(parsetreeflat(mystr))
print(mystr)