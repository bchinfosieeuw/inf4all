def count_letters(s: str) -> dict[str, int]:
    """
    >>> count_letters("aab") == {"a": 2, "b": 1}
    True
    >>> count_letters("") == {}
    True
    """
    myd = {"a": 2, "b": 1}
    #myd = {"c": 1,"a": 2, "b": 1, "d": 4}
    #myd = {}
    i = 1
    d = {}
    for let in s:
        if let in d:
            i += 1
        else:
            i = 1
        if d.get(let, 1):
            d[let] = i
    print(d)
    return d==myd
    
print(count_letters("aab"))
#print(count_letters("caabdddd"))
#print(count_letters(""))
