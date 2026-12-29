words = ["apple", "banana", "orange", "cat", "grapes"]

result = list(filter(lambda x: len(x) > 5, words))

print(result)