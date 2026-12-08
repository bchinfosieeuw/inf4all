#De functie moet dus een waarde toevoegen aan de dict. Die bevat eerst alleen key a 
#met value 1, daarna is key b met value 2 toegevoegd.
#Kijk vooral ook naar de namen van de parameters van de functie.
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
    #print(d == {"a": 1, "b": 2})#d["c"] = 3
    print(d == {key: value, key: value})#d["c"] = 3
    #print(key)
    #print(value)
    #print(d["a"])
    #print(d["b"])
    
#d = {"a": 1}#example 1
#set_value(d, "b", 2)
#d = {}#example 2
#set_value(d, "a", 9)