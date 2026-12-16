def list_duplicates(lst: list[object]) -> set[int]:
    """
    Return only the list elements with occurence more than once.
    
    >>> list_duplicates({1, 2, 3, 1, 3})
    {1, 3}
    """
    mylst1 = []
    mylst2 = []
    for c in lst:
        mylst1.append(c)
        if c not in mylst1:
            mylst1.append(c)
            break
        else:
            mylst2.append(c)
            break
    return mylst2
    
#mylist = [1, 2, 3, 1, 3]
mylist = [1, 2, 3, 1, 3, 2, 4, 2, 2]
print(list_duplicates(mylist))