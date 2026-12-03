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
            for each in v:
                l_val.append(leaf_values(each))
        elif isinstance(v,dict):
            for i,j in v.items():
                l_val.append(leaf_values(j))
        else:
            l_val.append(v)
    return l_val



x={"a": [1, {"b": 2, "c": [3, 4]}, 5], "d": 6}