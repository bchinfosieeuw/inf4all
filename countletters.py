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
        #n += 1
        d[let] = (d.get(let, 0))
        print(d)
    return d
    
print(count_letters("aab"))