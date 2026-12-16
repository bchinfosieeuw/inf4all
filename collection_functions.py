def list_duplicates(lst: list[object]) -> set[int]:
    """
    Return only the list elements with occurence more than once.
    
    >>> list_duplicates({1, 2, 3, 1, 3})
    {1, 3}
    """
    setonce = set(lst)
    setunion = set(set(lst) | setonce)
    setintersect = set(set(lst) & setonce)
    setdiff1 = set(set(lst) - setonce)
    setdiff2 = set(setonce - set(lst))
    #print(setonce)
    #print(setunion)
    #print(setintersect)
    #print(setdiff)
    listonce = list(setonce)
    listunion = list(setunion)
    listintersect = list(setintersect)
    listdiff1 = list(setdiff1)
    listdiff2 = list(setdiff2)
    #print(listonce)
    #print(listunion)
    #print(listintersect)
    #print(listdiff)
    occurtwice = []
    occurthrice = []
    lstDouble = listdiff1
    n = 0
    for i in range(len(lst)):
        for j in range(len(listintersect)):
            if lst[i]==listintersect[j]:
                n += 1
                occurtwice.append(lst[i])
    return occurtwice
    
#mylist = [1, 2, 3, 1, 3]
mylist = [1, 2, 3, 1, 3, 2, 4, 2, 2]
print(list_duplicates(mylist))