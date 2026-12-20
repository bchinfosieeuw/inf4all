def parsetreeflat(s1: str, s2: str) -> bool:
    """
    Bepaalt of de strings verschillend zijn.
    
    >>> is_different("abc", "abc")
    False
    
    >>> is_different("abc", "abd")
    True
    
    >>> is_different("abeeeec", "abdee")
    True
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

