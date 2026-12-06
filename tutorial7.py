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






def set_value(d: dict[str, int], key: str, value: int) -> None:
    """
    >>> d = {"a": 1}
    >>> set_value(d, "b", 2)
    >>> d == {"a": 1, "b": 2}
    True
    >>> set_value(d, "a", 9)
    >>> d == {"a": 9, "b": 2}
    True
    """
    ...

