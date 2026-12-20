def parsetreeflat(s1: str) -> str:
    """
    A.
    """
    mymin = len(s1)
    if len(s2) < len(s1):
        mymin = len(s2)
    if s1==s2=="":
        return False
    elif s1=="" or s2=="":
        return True
    for i in range(mymin):
        if s1[i]!=s2[i]:
            return True
    return False

