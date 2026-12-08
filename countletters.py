def count_letters(s: str) -> dict[str, int]:
    """
    >>> count_letters("aab") == {"a": 2, "b": 1}
    True
    >>> count_letters("") == {}
    True
    """
    key = ""
    n = 0
    w = 0
    d = {}
    for let in s:
        #print(let)
        #d[let] = n
        for i in range(w, len(s)):
        #if not d.get(i, 0):
        #n = i
            d[s[i]] = i+1
            print(i, end="")
        #if not d.get(n, 0):
            #n = i
            w += 1
    return d
    
print(count_letters("caabdddd"))#i023#n312


