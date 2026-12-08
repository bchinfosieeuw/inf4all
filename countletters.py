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
        if let in s:
            print(True)
            d[let] += 1
            n += 1
        else:
            n = 0
    return d
    
print(count_letters("aab"))