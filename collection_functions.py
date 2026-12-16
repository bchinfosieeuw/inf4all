def list_duplicates(lst: list[object]) -> set[int]:
    """
    Return only the list elements with occurence more than once.
    
    >>> list_duplicates({1, 2, 3, 1, 3})
    {1, 3}
    """
    mylst1 = lst
    mylst2 = []
    mylst3 = []
    print(mylst2)
    n = 1
    for c in mylst1:
        if c in mylst1 and n >= 0:
            mylst3.append(c)
        else:
            n = 0
        n += 1
    return mylst2
    
#mylist = [1, 2, 3, 1, 3]
mylist = [1, 2, 3, 1, 3, 2, 4, 2, 2]
print(list_duplicates(mylist))