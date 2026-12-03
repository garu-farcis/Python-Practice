"""10. Write a function that takes a nested
structure of lists and dictionaries and
returns a list of all leaf values (values that are
 not lists or dictionaries).
Sample Input: {"a": [1, {"b": 2, "c": [3, 4]}, 5], "d": 6}
Sample Output: [1, 2, 3, 4, 5, 6]
"""
def leaf_values(my_val):
    l_val=[]
    o_val=[]
    if isinstance(my_val,dict):
        for k,v in my_val.items():
            if isinstance(v,list):
                for each in v:
                    l_val.extend(leaf_values(each))
            elif isinstance(v,dict):
                for i,j in v.items():
                    l_val.extend(leaf_values(j))
            else:
                l_val.append(v)
    else:
        for each in my_val:
            if isinstance(each,list):
                    l_val.extend(leaf_values(each))
            elif isinstance(each,dict):
                for i,j in each.items():
                    l_val.extend(leaf_values(j))
            else:
                l_val.append(each)
    return l_val



x={"a": [1, {"b": 2, "c": [3, 4]}, 5], "d": 6}
result=leaf_values(x)
print(result)