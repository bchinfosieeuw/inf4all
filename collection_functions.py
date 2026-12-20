def list_duplicates(lst: list[object]) -> set[int]:
    """
    Return only the list elements with occurence more than once.
    
    >>> list_duplicates({1, 2, 3, 1, 3})
    {1, 3}
    
    >>> list_duplicates({1, 2, 3, 1, 3, 2, 4, 2, 2})
    {1, 2, 3}
    
    >>> list_duplicates({1, "ja", 3, 1, "nee"})
    {1}
    
    >>> list_duplicates({1, "ja", 3, 1, "ja"})
    {1, "ja"}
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

def mating_pairs(male: set[object], female: set[object]) -> set[
    tuple[object, object]]:
    """
    Return a pair of rats selected for voortplanting.
    
    >>> male = {11, 22}
    >>> female = {33, 44}
    >>> mating_pairs(male, female)
    [(11, 33), (22, 44)]
    
    >>> male = {55, 22}
    >>> female = {33, 44}
    >>> mating_pairs(male, female)
    [(55, 33), (22, 44)]
    
    >>> male = {11, 22, 55, 66}
    >>> female = {33, 44, 77, 88}
    >>> mating_pairs(male, female)
    [(11, 33), (22, 44), (55, 77), (66, 88)]
    
    >>> male = {11, 22, 55}
    >>> female = {33, 44, 77, 88}
    >>> mating_pairs(male, female)
    [(11, 33), (22, 44), (55, 77)]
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
    
    >>> minst_voorkomende('biefstukzwam': 5, 'gewone oesterzwam': 12, 
    'gewoon eekhoorntjesbrood': 2, 'porseleinzwam': 22, 'judasoor': 4)
    2
    
    >>> minst_voorkomende('biefstukzwam': 5)
    5
    
    >>> minst_voorkomende('biefstukzwam': 5, 'gewone oesterzwam': 1, 
    'gewoon eekhoorntjesbrood': 2, 'porseleinzwam': 22, 'judasoor': 4)
    1
    
    >>> minst_voorkomende('biefstukzwam': 5, 'gewone oesterzwam': 12, 
    'porseleinzwam': 22, 'judasoor': 4)
    4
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
    
#mydic = {'biefstukzwam': 5, 'gewone oesterzwam': 12, 
#'gewoon eekhoorntjesbrood': 2, 'porseleinzwam': 22, 'judasoor': 4}
#print(minst_voorkomende(mydic))

def tel_dubbele(d: dict[str, int]) -> int:
    """
    Return the number of values in the dictionary that occur more than once.
    
    >>> tel_dubbele({'red': 1, 'green': 1, 'blue': 2, 'yellow': 2})
    2
    
    >>> tel_dubbele({'red': 1, 'green': 1, 'blue': 2, 'yellow': 3})
    1
    
    >>> tel_dubbele({'red': 1, 'green': 1, 'blue': 2, 'yellow': 3, 'orange': 3})
    2
    
    >>> tel_dubbele({'red': 1})
    0
    """
    n = 0
    mylst = {}
    count = 1
    for key in d:
        if key in d and d.get(key, 0)==count:
            count = 1
            n += 1
        elif key in d:
            mylst[key] = count
            count += 1
    return n-1
    
#mylist = {'red': 1, 'green': 1, 'blue': 2, 'yellow': 2}
#mylist = {'red': 1, 'green': 1, 'blue': 2, 'yellow': 3}
#mylist = {'red': 1, 'green': 1, 'blue': 2, 'yellow': 3, 'orange': 3}
#print(tel_dubbele(mylist))


def is_normal(d: dict[str, int]) -> bool:
    """
    Returns whether the sum of the values of the dict equals 1.0
    
    >>> is_normal({'A': 0.2, 'B': 0.3, 'C': 0.5, 'D': 0.0})
    True
    
    >>> is_normal({'A': 0.2, 'B': 0.3, 'C': 0.5, 'D': 0.0, 'E': 0.1})
    False
    
    >>> is_normal({'A': 1})
    True
    
    >>> is_normal({'A': 0.8})
    False
    """
    sum = 0
    for key in d:
        sum += d.get(key, 0)
    if sum==1.0:
        mybool = True
    else:
        mybool = False
    return mybool
    
#print(is_normal({'A': 0.2, 'B': 0.3, 'C': 0.5, 'D': 0.0}))
#print(is_normal({'A': 0.2, 'B': 0.3, 'C': 0.5, 'D': 0.0, 'E': 0.1}))
#print(is_normal({'A': 1}))
#print(is_normal({'A': 0.8}))


def dict_intersect(d1: dict[str, int], d2: dict[str, int]) -> dict[str, int]:
    """
    Return a dictionary with keys and values present in both dictionaries.
    
    >>> dict_intersect({'red': 1, 'green': 1, 'blue': 2, 'yellow': 2}, 
    {'red': 1, 'green': 0, 'blue': 2, 'yellow': 3})
    {'red': 1, 'blue': 2}
    
    >>> dict_intersect({'red': 1, 'green': 1, 'blue': 2, 'yellow': 3}, 
    {'red': 4, 'green': 5, 'blue': 6, 'yellow': 6})
    {}
    
    >>> dict_intersect(
    {'red': 1, 'green': 1, 'blue': 2, 'yellow': 3, 'orange': 3}, 
    {'red': 1, 'green': 1, 'blue': 2, 'yellow': 3, 'orange': 3})
    {'red': 1, 'green': 1, 'blue': 2, 'yellow': 3, 'orange': 3}
    
    >>> dict_intersect({'red': 1, 'green': 2, 'blue': 3, 'yellow': 4}, 
    {'red': 1, 'green': 2, 'blue': 3, 'yellow': 4})
    {'red': 1, 'green': 2, 'blue': 3, 'yellow': 4}
    """
    d3 = {}
    for key1 in d1:
        for key2 in d2:
            if key1==key2 and d1.get(key1, 0)==d2.get(key2, 0):
                d3[key2] = d2.get(key2, 0)
    return d3
    
#mylist1 = {'red': 1, 'green': 1, 'blue': 2, 'yellow': 2}#{'red': 1, 'blue': 2}
#mylist2 = {'red': 1, 'green': 0, 'blue': 2, 'yellow': 3}
#mylist1 = {'red': 1, 'green': 1, 'blue': 2, 'yellow': 3}#{}
#mylist2 = {'red': 4, 'green': 5, 'blue': 6, 'yellow': 6}
#mylist1 = {'red': 1, 'green': 1, 'blue': 2, 'yellow': 3, 'orange': 3}#all
#mylist2 = {'red': 1, 'green': 1, 'blue': 2, 'yellow': 3, 'orange': 3}
#print(dict_intersect(mylist1, mylist2))


def get_valuable_letters(n: int) -> int:
    """
    Return the number of letters from the Scrabble alphabet with a value of at 
    least n.
    
    >>> get_valuable_letters(10)
    1
    
    >>> get_valuable_letters(1)
    26
    
    >>> get_valuable_letters(5)
    5
    
    >>> get_valuable_letters(11)
    0
    """
    scrabble_points = {
    'a': 1, 'b': 3, 'c': 5, 'd': 2, 'e': 1, 'f': 4, 'g': 3, 'h': 4, 'i': 2, 
    'j': 4,
    'k': 3, 'l': 3, 'm': 3, 'n': 1, 'o': 1, 'p': 3, 'q': 10, 'r': 2, 's': 2, 
    't': 2,
    'u': 4, 'v': 4, 'w': 5, 'x': 8, 'y': 8, 'z': 4}
    m = 0
    for key in scrabble_points:
        if scrabble_points.get(key, 0)>=n:
            m += 1
    return m

#print(get_valuable_letters(10))
#print(get_valuable_letters(1))
#print(get_valuable_letters(5))



#def emmeren(lst: list[int]) -> dict[str, int]:
    """
    Return a dictionary with the length of a sublist as key, and the list of 
    the sublists as value.
    
    >>> emmeren([[1,2,3], [3,4], [4,5]])
    {3: [[1, 2, 3]], 2: [[3, 4], [4, 5]]}
    
    >>> emmeren([[1,2,3,4], [3,4], [4,5]])
    {3: [[1, 2, 3, 4]], 2: [[3, 4], [4, 5]]}
    
    >>> emmeren([[1,2,3], [3,4], [4,5], [6,7]])
    {3: [[1, 2, 3]], 2: [[3, 4], [4, 5]]}
    
    >>> emmeren([[1,2,3]])
    {3: [[1, 2, 3]]}
    """
    mydict = {}
    k = []
    n = []
    #m = []
    max = 0
    count = 0
    q = []
    for i in range(len(lst)):
        for l in lst:
            k.append(len(l))
            if max < k[count]:
                max = k[count]
                count += 1#tab
        if k[i]==k[count-1]:
            n.append(lst[i])
        mydict[k[i]] = n
        if k[i]==max:
            lst[i] = []
        #j = 0
    #q = []
    #for l in lst:
            #for p in range(len(l)):
                #j += 1
            #if i==len(l):
        #q.append(l)
                #break
        #mydict[len(l)] = q
        #q = []
    #return mydict
    def selection_sort(l: list[int]) -> list[int]:
    """
    Sorteert de lijst `l` door deze aan te passen.
    Er wordt geen nieuwe lijst gemaakt.
    Moet wel `l` returnen.
    
    >>> selection_sort([1, 2, 3])
    [1, 2, 3]
    
    >>> selection_sort([2, 3, 1])
    [1, 2, 3]
    
    >>> selection_sort([3, 2, 1])
    [1, 2, 3]
    
    >>> selection_sort([3, 1, 2])
    [1, 2, 3]
    
    >>> selection_sort([1, 2, 3, 4, 5, 6])
    [1, 2, 3, 4, 5, 6]
    
    >>> selection_sort([5, 2, 1, 3, 6, 4])
    [1, 2, 3, 4, 5, 6]
    
    >>> selection_sort([2, 3, 1, 4, 6, 5])
    [1, 2, 3, 4, 5, 6]
    
    >>> selection_sort([3, 1, 2, 4, 6, 5])
    [1, 2, 3, 4, 5, 6]
    """
    current = 0
    for i in range(len(l)-1):
        #print(l)
        min = 0
        for k in range(len(l)):
            if l[k] > min:#set min back to maximum of list
                min = l[k]
        for j in range(i, len(l)):
            if l[j] < min:
                min = l[j]
                current = j
        dummy = l[current]
        l[current] = l[i]
        l[i] = dummy
    return l
    
def emmeren(lst: list[int]) -> dict[str, int]:
    """
    Return a dictionary with the length of a sublist as key, and the list of 
    the sublists as value.
    
    >>> emmeren([[1,2,3], [3,4], [4,5]])
    {3: [[1, 2, 3]], 2: [[3, 4], [4, 5]]}
    
    >>> emmeren([[1,2,3,4], [3,4], [4,5]])
    {3: [[1, 2, 3, 4]], 2: [[3, 4], [4, 5]]}
    
    >>> emmeren([[1,2,3], [3,4], [4,5], [6,7]])
    {3: [[1, 2, 3]], 2: [[3, 4], [4, 5]]}
    
    >>> emmeren([[1,2,3]])
    {3: [[1, 2, 3]]}
    """    
    mydict = {}
    k = []
    n = []
    m = []
    max = 0
    count = 0
    q = []
    i = 0
    for l in lst:
        k.append(len(l))
    print(k)
    for l in lst:
        if k[i]!=i:
            m.append(l)
        mydict[k[i]] = m
        m = []
        i += 1
    return mydict
    
#print(emmeren([[1,2,3], [3,4], [4,5]]))
print(emmeren([[1,2,3,4], [3,4], [4,5]]))
print(emmeren([[1,2,3], [3,4], [4,5], [6,7]]))
print(emmeren([[1,2,3], [3,4], [4,5], [1,4,3], [6,7]]))
print(emmeren([[1,2,3], [1,4,3], [3,4], [4,5], [6,7]]))
print(emmeren([[1,2,3], [1,4,3,4], [3,4], [4,5], [6,7]]))
#print(emmeren([[1,2,3]]))