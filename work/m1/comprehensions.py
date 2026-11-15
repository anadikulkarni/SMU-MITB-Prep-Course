# 1

even = [x**2 for x in range(21) if x % 2 == 0]
print(even)

# 2

sentence = "hi this is a small sentence to test things"

long_words = {word: len(word) for word in sentence.split() if len(word) > 3}
print(long_words)

# 3 

to_flatten = [[1, 2], [3], [4, 5, 6]]
flattened = [x for r in to_flatten for x in r]
print(flattened)

# an easy way to understand nested comprehensions is to look at the rest of it except for the starting x (for r in to_flatten for x in r). This clearly shows the 2 structures we're nesting

# actually in general, always ignore the first term in comprehensions initially for better understanding

# 4 

i_dict = {"Messi": 95, "Kane": 92, "Mbappe": 90, "Yamal": 88, "Olise": 88}

rev_dict = {k:v for v, k in i_dict.items()}
print(rev_dict)

# If two keys share a value in the initial dict, the second one to be reversed will overwrite and be the only one shown in the reversed dict

#5 

names = ["Messi", "Yamal", "Kane"]
first_l = [x[0].lower() for x in names]
print(first_l)

