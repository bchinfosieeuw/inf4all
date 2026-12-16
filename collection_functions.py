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
    for c in mylst2:
        for d in mylst1:
            if d==c:
                mylst3.append(c)
            else:
                break
    return mylst3
    
#mylist = [1, 2, 3, 1, 3]
mylist = [1, 2, 3, 1, 3, 2, 4, 2, 2]
print(list_duplicates(mylist))