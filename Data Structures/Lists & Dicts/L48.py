"""10. Write a function that takes a nested
structure of lists and dictionaries and
returns a list of all leaf values (values that are
 not lists or dictionaries).
Sample Input: {"a": [1, {"b": 2, "c": [3, 4]}, 5], "d": 6}
Sample Output: [1, 2, 3, 4, 5, 6]
"""
def leaf_values(my_dict):
    l_val=[]
    o_val=[]
    for k,v in my_dict.items():
        if isinstance(v,list):
            o_val.extend(leaf_values(v))
        elif isinstance(v)



x={"a": [1, {"b": 2, "c": [3, 4]}, 5], "d": 6}