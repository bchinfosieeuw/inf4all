def list_duplicates(lst: list[object]) -> set[int]:
    """
    >>> list_duplicates({1, 2, 3, 1, 3})
    {1, 3}
    """
    myset = {}
    yourset = {}
    myset.add(lst)
    return myset
    
mylist = [1, 2, 3, 1, 3]
print(list_duplicates())