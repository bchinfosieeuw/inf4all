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
    myget = ""
    for let in s:
        #print(True)
        #d[let] = n
        #n += 1
        myget.append(d.get(let, 0))
        print(myget)
    return d
    
print(count_letters("aab"))