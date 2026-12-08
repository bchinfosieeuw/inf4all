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
    print(d)
    d = {"a": 9}
    d = {"b": 2}
    print(d)
    print(d == {"a": 9, "b": 2})
    
set_value([], "", 0)