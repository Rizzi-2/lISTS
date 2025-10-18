mixed_list = [1, "Hello", 2.20, True,["apple", 2, False]]
print(mixed_list)

print(mixed_list[1])
print(mixed_list[-1])
print('The length of the list =', len(mixed_list))
print("Finding out the last element of a list using formula: ", mixed_list[len(mixed_list)-1] )

numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(numbers[2:9])
print(numbers[:7])
print(numbers[1:])
print(numbers[::2])

print(numbers[::-1])

numbers[-1] = 1000
print(numbers)

fruits = ["apple", "banana", "cherry", "mango", "dates"]

fruits.append("tomato")
print(fruits)
fruits.insert(1, "strawberry")
print(fruits)
fruits.extend(["cucumber", "carrots"])
print(fruits)

fruits.pop()
print(fruits)
fruits.pop(1)
print(fruits)
fruits.remove("cucumber")
print(fruits)
del fruits[2]
print(fruits)
fruits.clear()
print(fruits)
