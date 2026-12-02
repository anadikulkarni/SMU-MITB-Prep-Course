def add(x, items = []):
    items.append(x)
    return items

print(add(1))
print(add(2))

# never use a mutable object (list, dict, set) as a default argument. It is created once when the function is defined, not every time the function is called. In this case, every call is appending to the same list items

def fixed_add(x, items=None):
    if items is None:
        items = []
    items.append(x)
    return items

print(fixed_add(1))
print(fixed_add(2))

# by setting the default argument to None instead of a mutable object, we are ensuring each call is creating a new object