def list_duplicates(lst: list[object]) -> set[int]:
    """
    Return only the list elements with occurence more than once.
    
    >>> list_duplicates({1, 2, 3, 1, 3})
    {1, 3}
    
    >>> list_duplicates({1, 2, 3, 1, 3, 2, 4, 2, 2})
    {1, 2, 3}
    """
    mylst1 = lst
    mylst3 = []
    mylst4 = list(set(mylst1))
    #print(mylst4)
    for c in mylst1:
        if c not in mylst4:
            mylst3.append(c)
        if c in mylst4:
            mylst4.remove(c)
    #print(mylst4)
    mylst2 = set(mylst3)
    return mylst2
    
#mylist = [1, 2, 3, 1, 3]
#mylist = [1, 2, 3, 1, 3, 2, 4, 2, 2]
#print(list_duplicates(mylist))

def mating_pairs(male: set[object], female: set[object]) -> set[tuple[object, object]]:
    """
    Return a pair of rats selected for voortplanting.
    
    >>> male = {11, 22}
    >>> female = {33, 44}
    >>> mating_pairs(male, female)
    [(11, 33)]
    
    >>> male = {55, 22}
    >>> female = {33, 44}
    >>> mating_pairs(male, female)
    [(22, 33)]
    """
    myset = []
    t1 = (male.pop(), female.pop())
    myset.append(t1)
    return myset
    
#male = {11, 22}
#female = {33, 44}
#male = {55, 22}
#female = {33, 44}
#print(mating_pairs(male, female))


def count_values(d: dict[str, int]) -> int:
    """
    Return the number of unique values in a dictionary.
    
    >>> count_values('red': 1, 'green': 1, 'blue': 2)
    2
    
    >>> count_values('red': 1, 'green': 1, 'blue': 2, 'yellow': 1)
    2
    
    >>> count_values('red': 1, 'green': 1, 'blue': 2, 'yellow': 2)
    2
    
    >>> count_values('red': 1, 'green': 1, 'blue': 2, 'yellow': 3)
    3
    """
    n = 0
    m = 0
    for k in d:
        if d[k]==m:
            n += 1
        m += 1
    return n
    
#mydic = {'red': 1, 'green': 1, 'blue': 2}
#mydic = {'red': 1, 'green': 1, 'blue': 2, 'yellow': 1}
#mydic = {'red': 1, 'green': 1, 'blue': 2, 'yellow': 2}
#mydic = {'red': 1, 'green': 1, 'blue': 2, 'yellow': 3}
#print(count_values(mydic))



def minst_voorkomende(d: dict[str, int]) -> str:
    """
    Return the key with the minimal value.
    
    >>> minst_voorkomende('biefstukzwam': 5, 'gewone oesterzwam': 12, 'gewoon eekhoorntjesbrood': 2, 'porseleinzwam': 22, 'judasoor': 4)
    2
    """
    max = 0
    for k in d:
        if max < d[k]:
            max = d[k]
    min = max
    for k in d:
        if min > d[k]:
            min = d[k]
    for key, value in d.items():
        if value==min:
            mystr = key
    return mystr
    
#mydic = {'biefstukzwam': 5, 'gewone oesterzwam': 12, 'gewoon eekhoorntjesbrood': 2, 'porseleinzwam': 22, 'judasoor': 4}
#print(minst_voorkomende(mydic))

def tel_dubbele(d: dict[str, int]) -> int:
    """
    Return the number of values in the dictionary that occur more than once.
    
    >>> tel_dubbele({'red': 1, 'green': 1, 'blue': 2, 'yellow': 2})
    2
    
    >>> tel_dubbele({'red': 1, 'green': 1, 'blue': 2, 'yellow': 3})
    1
    """
    n = 0
    mylst1 = d
    mylst3 = {}
    mylst4 = {}
    mylst5 = []
    count = 0
    #print(mylst4)
    for key in d:
        print(mylst1.get(key, 0))
        if key in d and d[key]==1 and mylst1.get(key, 0) > 0:
            mylst5.append(count)
            count += 1
        elif key in d:
            mylst3[key] = 1
    print(mylst5)
    mylst2 = {}
    #for myk in mylst5:
    #    if mylst5.get(myk, 0) ==2:
    #        n += 1
    return len(mylst5)
    
mylist = {'red': 1, 'green': 1, 'blue': 2, 'yellow': 2}
#mylist = {'red': 1, 'green': 1, 'blue': 2, 'yellow': 3}
print(tel_dubbele(mylist))