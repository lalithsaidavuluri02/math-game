# Learn functions in Python
def say_hello(name):
    print("Hello", name)

def add_numbers(a, b):
    return a + b

name = input("What is your name? ")
say_hello(name)

x = int(input("Type a number: "))
y = int(input("Type another number: "))
result = add_numbers(x, y)
print("The sum is", result)
