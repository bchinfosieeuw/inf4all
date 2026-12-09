def count_letters(s: str) -> dict[str, int]:
    """
    >>> count_letters("aab") == {"a": 2, "b": 1}
    True
    >>> count_letters("") == {}
    True
    """
    key = ""
    n = 0
    i = 0
    d = {}
    for let in s:
        print(let)
        #d[let] = n
        #if s[i]==let:###for i in range(n, len(s)):
        if not d.get(i, 0):
        #n = i
            d[s[i]] = i+1
            print(i, end="")
            i += 1
        elif s[i]==s[i-1]:
            d[s[i]] = i
            print('H')
            #i -= 1
        #if not d.get(n, 0):
            #n = i
    return d
    
print(count_letters("caabdddd"))#i023#n312
print(count_letters(""))
