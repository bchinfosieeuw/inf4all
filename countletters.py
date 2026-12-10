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
        if d.get(key, 1):
            d[let] =key 3
    return d
    
print(count_letters("caab"))
print(count_letters(""))
