# 9. Accessing an Item that does Not Exist
# what happens if you use an index that is to big?
fruits = ("Apple", "Banana", "Orange")
print(fruits[5])

# 10. Tuple slicing
# Slicing means selective a part of a tuple.
# Thesyntax is:
# tuple_name[start:end]
# The start position is included, but the end position is not included.
# Example:
numbers = (10, 20, 30, 40, 50)
print(numbers[1:4])

# Other examples:
numbers = (12, 20, 30, 40, 50)
print(numbers[:3])
print(numbers[2:])
print(numbers[:])

# 11. Slicing with steps
# A step tells Python how many positions to skip.
numbers = (1, 2, 3, 4, 5, 6, 7, 8)
print(numbers[::2])

# Another example:
print(numbers[::3])

# 12. Reversing a Tuple
# we can use slicing to reverse a tuple.
animals = ("Cat", "Dog", "Rabbit", "Lion")
print(animals[::-1])

# Part 3: Tuple Fucntion and Methods
# 13. finding the number of items with len()
# The len() function counts the items