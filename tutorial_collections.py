"""
tutorial_collections.py

Kopieer elke functie uit de uitleg hiernaast naar dit bestand en vul daarna
de body in. Klik op de knop doctest om je werk te controleren.
"""


def make_tuple() -> tuple[int, int, int]:
    """
    >>> make_tuple()
    (1, 2, 3)
    """
    return (1, 2, 3)
    



def first_of_tuple(t: tuple[int, int, int]) -> int:
    """
    >>> first_of_tuple((10, 20, 30))
    10
    >>> first_of_tuple((7, 8, 9))
    7
    """
    return t[0]



def pair(name: str, age: int) -> tuple[str, int]:
    """
    >>> pair("Sam", 20)
    ('Sam', 20)
    >>> pair("Kim", 31)
    ('Kim', 31)
    """
    return name, age
    



def swap(t: tuple[int, int]) -> tuple[int, int]:
    """
    >>> swap((1, 2))
    (2, 1)
    >>> swap((5, 5))
    (5, 5)
    """
    a, b = (t[1], t[0])
    return a, b



def make_set() -> set[int]:
    """
    >>> make_set() == {1, 2, 3}
    True
    """
    return {1, 2, 3}





def has_item(s: set[int], x: int) -> bool:
    """
    >>> has_item({1, 2, 3}, 2)
    True
    >>> has_item({1, 2, 3}, 5)
    False
    """
    return x in s
    



def add_item(s: set[int], item: int) -> None:
    """
    >>> s = {1, 2}
    >>> add_item(s, 3)
    >>> s == {1, 2, 3}
    True
    >>> add_item(s, 2)
    >>> s == {1, 2, 3}
    True
    """
    s.add(item)



def union_of_sets(a: set[int], b: set[int]) -> set[int]:
    """
    >>> union_of_sets({1, 2}, {2, 3}) == {1, 2, 3}
    True
    >>> union_of_sets(set(), {4}) == {4}
    True
    """
    return a | b



def count_different(xs: list[int]) -> int:
    """
    >>> count_different([1, 2, 2, 3, 1])
    3
    >>> count_different([])
    0
    """
    return len(set(xs))



def make_dict() -> dict[str, int]:
    """
    >>> make_dict() == {"a": 1, "b": 2}
    True
    """
    return {"a": 1, "b": 2}




def get_value(d: dict[str, int], key: str) -> int:
    """
    >>> get_value({"x": 10, "y": 20}, "y")
    20
    >>> get_value({"x": 10, "y": 20}, "x")
    10
    """
    return d[key]






#d = {"a": 1}#example 1
#d = {}#example 2
def set_value(d: dict[str, int], key: str, value: int) -> None:
    #De functie moet dus een waarde toevoegen aan de dict. Die bevat eerst alleen key a 
    #met value 1, daarna is key b met value 2 toegevoegd.
    #Kijk vooral ook naar de namen van de parameters van de functie.
    """
    >>> d = {"a": 1}
    >>> set_value(d, "b", 2)
    >>> d == {"a": 1, "b": 2}
    True
    >>> set_value(d, "a", 9)
    >>> d == {"a": 9, "b": 2}
    True
    """
    d[key] = value
    #d == {key: value, key: value}
    
#set_value(d, "b", 2)




def has_key(d: dict[str, int], key: str) -> bool:
    """
    >>> has_key({"a": 1, "b": 2}, "b")
    True
    >>> has_key({"a": 1, "b": 2}, "z")
    False
    """
    return key in d


def get_or_zero(d: dict[str, int], key: str) -> int:
    """
    >>> get_or_zero({"a": 5}, "a")
    5
    >>> get_or_zero({"a": 5}, "b")
    0
    """
    return d.get(key, 0)
    



def total_value(d: dict[str, int]) -> int:
    """
    >>> total_value({"x": 10, "y": 20})
    30
    >>> total_value({})
    0
    """
    sum = 0
    for key, value in d.items():
        sum += value
    return sum


myd = {"a": 2, "b": 1}
#myd = {"c": 1,"a": 2, "b": 1, "d": 4}
#myd = {}
def count_letters(s: str) -> dict[str, int]:
    """
    >>> count_letters("aab") == {"a": 2, "b": 1}
    True
    >>> count_letters("") == {}
    True
    """
    i = 1
    d = {}
    for let in s:
        if let in d:
            i += 1
        else:
            i = 1
        if d.get(let, 1):
            d[let] = i
    return d==myd
    
#print(count_letters("aab"))
#print(count_letters("caabdddd"))
#print(count_letters(""))



#myd = {"a": 1, "b": 2}
#myd = {"a": 1, "b": 2, "c": 4}
#myd = {"a": 3}
#myd = {}
def invert_dict(d: dict[str, int]) -> dict[int, str]:
    """
    >>> invert_dict({"a": 1, "b": 2}) == {1: "a", 2: "b"}
    True
    >>> invert_dict({}) == {}
    True
    """
    newd = {}
    for key, value in d.items():
        newd[value] = key
    return newd
    
#print(invert_dict(myd))


