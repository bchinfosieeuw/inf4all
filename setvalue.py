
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
    d = {key: value}
    print(d == {key: value, key: value})
    
#d = {"a": 1}#example 1
#set_value(d, "b", 2)
#d = {}#example 2
#set_value(d, "a", 9)