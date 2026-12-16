def list_duplicates(lst: list[object]) -> set[int]:
    """
    Return only the list elements with occurence more than once.
    
    >>> list_duplicates({1, 2, 3, 1, 3})
    {1, 3}
    """
    occurences = []
    mylst2 = lst
    mylst3 = []
    for n in range(len(lst):
        for d in lst:
            if c==d:
                mylst2.remove(c)
    return mylst2
    
#mylist = [1, 2, 3, 1, 3]
mylist = [1, 2, 3, 1, 3, 2, 4, 2, 2]
print(list_duplicates(mylist))