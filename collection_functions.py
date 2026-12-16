def list_duplicates(lst: list[object]) -> set[int]:
    """
    Return only the list elements with occurence more than once.
    
    >>> list_duplicates({1, 2, 3, 1, 3})
    {1, 3}
    """
    occuronce = set(lst)
    occurunion = set(set(lst) | occuronce)
    occurintersect = set(set(lst) & occuronce)
    occurdiff = set(set(lst) - occuronce)
    #print(occurunion)
    #print(occurintersect)
    #print(occurdiff)
    listonce = list(occurdiff)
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