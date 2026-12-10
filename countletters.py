def count_letters(s: str) -> dict[str, int]:
    """
    >>> count_letters("aab") == {"a": 2, "b": 1}
    True
    >>> count_letters("") == {}
    True
    """
    key = ""
    n = 0
    i = 1
    d = {}
    for let in s:
        if let in d:#d.get(let, i):
            i += 1
        else:
            i = 1
        if d.get(let, 1):
            d[let] = i
        #if not let in d:
        #    i = 1
    return d
    
print(count_letters("caabdddd"))
print(count_letters(""))
