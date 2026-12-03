"""10. Write a function that takes a nested
structure of lists and dictionaries and
returns a list of all leaf values (values that are
 not lists or dictionaries).
Sample Input: {"a": [1, {"b": 2, "c": [3, 4]}, 5], "d": 6}
Sample Output: [1, 2, 3, 4, 5, 6]
"""
def leaf_values(my_val):
    l_val = []

    if isinstance(my_val, dict):
        for v in my_val.values():
            l_val.extend(leaf_values(v))

    elif isinstance(my_val, list):
        for each in my_val:
            l_val.extend(leaf_values(each))

    else:
        l_val.append(my_val)

    return l_val



x={"a": [1, {"b": 2, "c": [3, 4]}, 5], "d": 6}
result=leaf_values(x)
print(result)