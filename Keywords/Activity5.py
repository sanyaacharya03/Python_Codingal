def even_or_odd(number):
    if number % 2 == 0:
        return "even"
    return "odd"
number = int(input("Enter a number"))
print (even_or_odd(number))