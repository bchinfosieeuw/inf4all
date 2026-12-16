def list_duplicates() -> set[int]:
    """
    >>> list_duplicates({1, 2, 3, 1, 3})
    {1, 2, 3, 1, 3}
    """
    return {1, 2, 3}
    
mylist = {1, 2, 3, 1, 3}
print(list_duplicates())