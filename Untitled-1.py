
#2. Find the Sum of Digits of a Number
#Question: Write a Python program to find the sum of the digits of the number 987.

number = 987
for digit in str(number):
    print(digit)
numbers = [1, 2, 3, 4, 5]
total = sum(numbers, 100)
#print(total)
sum_of_digits = sum(int(digit) for digit in str(number))
print(sum_of_digits)

# List comprehension
print("List comprehension vs Generator expression")
print([x * x for x in range(5)])   # creates a full list in memory: [0, 1, 4, 9, 16]

# Generator expression
print(sum(x * x for x in range(5)))   # creates values on the fly, no list stored

