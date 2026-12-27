def perimeter_square(x):
    return x*x
def perimeter_rectangle(x,y):
    return x*y
print ("a) Find perimeter for square")
print ("b) Find perimeter for rectangle")

choice = input("Choose a or b: ")
if choice == "a":
    num_1 = int(input("Choose a number: "))
    print (perimeter_square(num_1))
elif choice == "b":
    num_1 = int(input("Choose a number: "))
    num_2 = int(input("Choose a number: "))
    print(perimeter_rectangle(num_1, num_2))
else:
    print("Invalid input message.")

