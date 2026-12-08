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
        for i in range(, ilen(s)):
        #if not d.get(i, 0):
        #n = i
            d[s[n]] = i
            print(n)
        #if not d.get(n, 0):
            n = i
        i = 0
        n = 0
    return d
    
print(count_letters("caab"))#i023#n312