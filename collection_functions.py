def list_duplicates(lst: list[object]) -> set[int]:
    """
    Return only the list elements with occurence more than once.
    
    >>> list_duplicates({1, 2, 3, 1, 3})
    {1, 3}
    """
    mylst1 = lst
    mylst2 = list(set(lst))
    mylst3 = []
    print(mylst2)
    n = 0
    for c in mylst1:
        if n==0:
            mylst3.append(c)
        for d in mylst3:
            if d in mylst2 and n==0:
                n += 1
            elif n > 0:
                mylst3.append(c)
                n = 0
                break
    return mylst3
    
#mylist = [1, 2, 3, 1, 3]
mylist = [1, 2, 3, 1, 3, 2, 4, 2, 2]
print(list_duplicates(mylist))