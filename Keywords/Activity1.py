a = input("Type a word: ").upper()
for i in a:
    if i == "A":
        print("A is found")
        break
    else:
        print("A not found")