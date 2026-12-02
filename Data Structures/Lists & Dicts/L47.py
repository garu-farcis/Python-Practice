"""9. Given a deeply nested dictionary,
write a function that replaces all values of a
specific key with a new value, no matter how deep the key appears.
Sample Input:
data = {"a": 1, "b": {"x": 10, "y": {"x": 20}}, "x": 5}
key = "x"
new_value = 99
Sample Output: {"a": 1, "b": {"x": 99, "y": {"x": 99}}, "x": 99}"""

def change_key_val(my_dict,key,new_val):
    for k,v in my_dict.items():
        if k==key:
            my_dict[k]=new_val
        elif isinstance(v,dict):
                    my_dict[k]=change_key_val(v,key,new_val)
        else:
            my_dict[k]=v
    return my_dict


data = {"a": 1, "b": {"x": 10, "y": {"x": 20}}, "x": 5}
key = "x"
new_value = 99
res=change_key_val(data,key,new_value)
print(res)


