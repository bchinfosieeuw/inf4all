def list_duplicates(lst: list[object]) -> set[int]:
    """
    Return only the list elements with occurence more than once.
    
    >>> list_duplicates({1, 2, 3, 1, 3})
    {1, 3}
    """
    setonce = set(lst)
    setunion = set(set(lst) | setonce)
    setintersect = set(set(lst) & setonce)
    occurdiff = set(set(lst) - occuronce)
    print(occurunion)
    print(occurunion)
    print(occurintersect)
    print(occurdiff)
    listdiff = list(occurdiff)
    listunion = list(occurunion)
    listintersect = list(occurintersect)
    print(listonce)
    print(listunion)
    print(listintersect)
    occurtwice = []
    return occurtwice
    
#mylist = [1, 2, 3, 1, 3]
mylist = [1, 2, 3, 1, 3, 2, 4, 2, 2]
print(list_duplicates(mylist))