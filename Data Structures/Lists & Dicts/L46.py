"""8. Write a function that converts a nested list of
 key-value pairs into a nested dictionary.
Sample Input: [["a", [["b", 2], ["c", 3]]], ["d", 4]]
Sample Output: {"a": {"b": 2, "c": 3}, "d": 4}"""

def nested_dicts(my_list, p_key=""):
    my_dict={}
    for each in my_list:
        # new_key = p_key if p_key else each
        key=each[0]
        val=each[1]
        if isinstance(each,list):
            my_dict[key]=nested_dicts(val)
        else:

            my_dict[key]=val

    return my_dict


x=[["a", [["b", 2], ["c", 3]]], ["d", 4]]
results=nested_dicts(x)
print(results)

# z=[["b", 2], ["c", 3]]
# my_d=dict(z)
# print(my_d)