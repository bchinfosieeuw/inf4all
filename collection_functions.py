def list_duplicates(lst: list[object]) -> set[int]:
    """
    Return only the list elements with occurence more than once.
    
    >>> list_duplicates({1, 2, 3, 1, 3})
    {1, 3}
    """
    occurences = []
    mylst2 = []
    mylst3 = []
    n = 0
    for c in lst:
        for d in lst:
            if c==d and len(occurences) < len(lst):
                occurences.append(c)
    return occurences
    
#mylist = [1, 2, 3, 1, 3]
mylist = [1, 2, 3, 1, 3, 2, 4, 2, 2]
print(list_duplicates(mylist))