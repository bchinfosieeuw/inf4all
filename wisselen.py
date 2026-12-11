myd = {"a": 1, "b": 2}
myd = {"a": 1, "b": 2, "c": 4}
myd = {"a": 3}
myd = {"a": 3}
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
    
print(invert_dict(myd))