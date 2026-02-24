from functools import reduce

numbers = [1, 2, 3, 4]
added = reduce(lambda x, y:x + y, numbers)
print(added)
