def parsechunk(lst: list[object], n: int) -> list[objects]:
    """
    Place chucks of length n in a new list of lists.
    
    >>> parsechunk([0, 1, 2, 3], 1)
    [[0], [1], [2], [3]]
    
    >>> parsechunk([1, 0, 3, 4, 5], 4)
    [[1, 0, 3, 4]]
    
    >>> parsechunk([1, 0, 0, 4, 5], 5)
    [[1, 0, 0, 4, 5]]
    
    >>> parsechunk([0], 1)
    [[0]]
    
    >>> parsechunk([0, 1, 2, 3], 2)
    [[0, 1], [2, 3]]
    
    >>> parsechunk([0, 1, 2, 3], 5)
    [[0, 1, 2, 3]]
    """
    templist = []
    newlist = []
    j = 0
    mylst = []
    for word in lst:
        word.replace(' ', ', ')
    print(mylst)
    for i in range(len(lst)):
        if i < n+j:
            templist.append(lst[i])
        if len(templist)==n:
            newlist.append(templist)
            i += n-1
            templist = []
            j += n+1
        elif i==j+1:
            newlist.append(templist)
        if n <= len(lst):
            j+=1
    return newlist
    
if __name__ == '__main__':
    print(parsechunk([0 1 2 3], 1))
    print(parsechunk([1 0 0 4 5], 5))
    print(parsechunk([0], 1))
    print(parsechunk([1, 0, 3, 4, 5], 4))
    print(parsechunk([0, 1, 2, 3], 2))
    print(parsechunk([0, 1, 2, 3], 5))