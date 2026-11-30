"""8. Write a function that converts a nested list of
 key-value pairs into a nested dictionary.
Sample Input: [["a", [["b", 2], ["c", 3]]], ["d", 4]]
Sample Output: {"a": {"b": 2, "c": 3}, "d": 4}"""

def nested_dicts(my_list, p_key=""):
    my_dict={}
    for each in my_list:
        new_key= p_key if p_key else each
        if isinstance(each,list):
            val= my_dict.update(nested_dicts(each))
            if isinstance(val,list):
                my_dict.update(nested_dicts(val))
            else:
                my_dict[new_key]=dict(val)
        else:
            my_dict[new_key]=each
        return my_dict


x=[["a", [["b", 2], ["c", 3]]], ["d", 4]]
results=nested_dicts(x)
print(results)

