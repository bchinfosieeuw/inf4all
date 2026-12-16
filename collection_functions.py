

def mating_pairs(male: set[object], female: set[object]) -> set[tuple[object, object]]:
    """
    Return only the list elements with occurence more than once.
    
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
male = {55, 22}
female = {33, 44}
print(mating_pairs(male, female))