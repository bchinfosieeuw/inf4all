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
    mylst4 = list(set(mylst3))
    print(mylst4)
    for c in mylst1:
        if n==0:
            n += 1
        elif c not in mylst4:
            n = 0
        else:
            mylst3.append(c)
    print(mylst3)
    print(mylst4)
    return mylst3
    
#mylist = [1, 2, 3, 1, 3]
mylist = [1, 2, 3, 1, 3, 2, 4, 2, 2]
print(list_duplicates(mylist))