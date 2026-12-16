def list_duplicates(lst: list[object]) -> set[int]:
    """
    Return only the list elements with occurence more than once.
    
    >>> list_duplicates({1, 2, 3, 1, 3})
    {1, 3}
    """
    mylst1 = []
    mylst2 = []
    mylst3 = []
    for c in lst:
        #mylst1.append(c)
        if c in mylst2:
            mylst3.append(c)
        else:
            mylst3.append(c)
    return mylst3
    
#mylist = [1, 2, 3, 1, 3]
mylist = [1, 2, 3, 1, 3, 2, 4, 2, 2]
print(list_duplicates(mylist))