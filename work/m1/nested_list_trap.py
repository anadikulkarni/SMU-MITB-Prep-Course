grid = [[0] * 2] * 3
print(grid)
grid[0][0] = 1
print(grid)

# We wanted only the first element of the first nested list to be made 1, but the first element of every nested list was made 1!

# The outer "* 3" doesn't multiply the list into 3, it creates copies that point to the same object! Changes to the first one will modify the others

# The inner "* 2" successfully multiplies the list into 2 copies because the list content is an integer with is immutable

print("fixed version: ")

fixed_grid = [[0]*3 for x in range(3)]
print(fixed_grid)
fixed_grid[0][0] = 1
print(fixed_grid)

