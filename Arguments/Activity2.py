def cube(number):
    number = number**3
    print(number)
number = int(input("Enter a number: "))
cube(number)
def divisible_by_three(number):
    if number%3 == 0:
        cube(number)
    else:
        print("Cube is not divisible by 3")
divisible_by_three(number)