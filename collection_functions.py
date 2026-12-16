def list_duplicates(lst: list[object]) -> set[int]:
    """
    Return only the list elements with occurence more than once.
    
    >>> list_duplicates({1, 2, 3, 1, 3})
    {1, 3}
    """
    mylst1 = lst
    mylst2 = list(set(lst))
    mylst3 = []
    #print(mylst2)
    n = 0
    mylst4 = list(set(mylst1))
    print(mylst4)
    for c in mylst1:
        if c not in mylst4:
            mylst3.append(c)
        if c in mylst4:
            mylst4.remove(c)
    print(mylst4)
    #print(mylst3)
    return mylst3
    
#mylist = [1, 2, 3, 1, 3]
mylist = [1, 2, 3, 1, 3, 2, 4, 2, 2]
print(list_duplicates(mylist))