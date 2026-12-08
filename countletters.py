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
            print(i)
        d[let] = i+1
        i = 0
        n += 1
        #if not d.get(n, 0):
        #    n = 0
    return d
    
print(count_letters("caab"))