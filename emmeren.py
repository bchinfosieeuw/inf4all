#Bij emmeren verwacht ik het patroontje om een dict dynamisch aan te maken in een loop:
#for/while ...:
#if key in d:
#d[key].append(...)
#else:
#nieuwe lijst aanmaken voor d[key]
#Beetje vaag omschreven, maar ik bedoel zoals `count_letters` in de vorige opdracht.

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
    m = []
    i = 0
    for l in lst:
        k.append(len(l))
    for q in range(len(lst)):
        i = 0
        for p in lst:
            if len(p)-3==q:
                m.append(p)
                mydict[p[q]+i] = m
            i+=1#
        m = []
    return mydict
    
#print(emmeren([[1,2,3], [3,4], [4,5]]))
print(emmeren([[1,2,3,4], [3,4], [4,5]]))
print(emmeren([[1,2,3], [3,4], [4,5], [6,7]]))
print(emmeren([[1,2,3], [3,4], [4,5], [1,4,3], [6,7]]))
print(emmeren([[1,2,3], [1,4,3], [3,4], [4,5], [6,7]]))
print(emmeren([[1,2,3], [1,4,3,4], [3,4], [4,5], [6,7]]))
#print(emmeren([[1,2,3]]))