def list_duplicates(lst: list[object]) -> set[int]:
    """
    >>> list_duplicates({1, 2, 3, 1, 3})
    {1, 3}
    """
    myset = []
    yourset = [{}]
    for c in lst:
        myset.add(c)
    return yourset
    
mylist = [1, 2, 3, 1, 3]
print(list_duplicates(mylist))