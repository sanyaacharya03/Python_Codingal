def add(P, Q):
    return P+Q
def subtract(P, Q):
    return P - Q
def multiply(P, Q):
    return P * Q
def divide(P, Q):
    return P/Q
print("a) Add")
print("b) Subtract")
print("c) Multiply")
print("d) Divide")

choice = input("Enter choice: a, b, c, d: ").lower()
num_1 = int(input("Enter first number"))
num_2 = int(input("Enter second number"))

if choice == "a":
    print (add(num_1, num_2))

elif choice == "b":
    print (subtract(num_1, num_2))
    
elif choice == "c":
    print (multiply(num_1, num_2))
elif choice == "d":
    print (divide(num_1, num_2))
else:
    print("Invalid input message.")
