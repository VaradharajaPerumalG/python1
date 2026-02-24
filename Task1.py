import functools as ft

numbers = [1, 2, 3, 4]
added = ft.reduce(lambda x, y:x + y, numbers)
print(added)
