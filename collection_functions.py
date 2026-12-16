def list_duplicates(lst: list[object]) -> set[int]:
    """
    Return only the list elements with occurence more than once.
    
    >>> list_duplicates({1, 2, 3, 1, 3})
    {1, 3}
    """
    occurences = []
    mylst1 = lst
    mylst2 = list(set(lst))
    mylst3 = []
    print(mylst2)
    n = 1
    for c in mylst1:
        if c in mylst1:
            n = 0
            #if d==c:
            occurences.append(c)
            mylst3 = set(occurences)
        n += 1
    return mylst3
    
#mylist = [1, 2, 3, 1, 3]
mylist = [1, 2, 3, 1, 3, 2, 4, 2, 2]
print(list_duplicates(mylist))