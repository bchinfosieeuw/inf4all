def count_letters(s: str) -> dict[str, int]:
    """
    >>> count_letters("aab") == {"a": 2, "b": 1}
    True
    >>> count_letters("") == {}
    True
    """
    key = ""
    n = 0
    d = {}
    for let in s:
        #print(True)
        #d[let] = n
        for i in range(n, len(s)):
        #if not d.get(i, 0):
        #n = i
            d[s[i]] = i+1
            #print(n)
        #if not d.get(n, 0):
            #n = i
    return d
    
print(count_letters("caab"))#i023#n312


