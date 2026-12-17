import random

def fizzbuzz(number):

    if number % 3 == 0 and number % 5 == 0:
        print("FizzBuzz")

    elif number % 3 == 0:
        print("Fizz")

    elif number % 5 == 0:
        print("Buzz")

    else:
        print(number)


numbers = []

for i in range(15):
    numbers.append(random.randint(1, 100))
for number in numbers:
    print("Number:", number)
    fizzbuzz(number)
for number in numbers:
    print("Number:", number)
    fizzbuzz(number)