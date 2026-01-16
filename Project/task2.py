import random
password = input("Enter your password: ")
if len(password) < 9:
    print("\nPassword too short.")
    exit()
for i in range(3):
    position = random.randint(1, len(password))
    letter = input(f"\nEnter letter at position {position}: ")
    if letter == password[position - 1]:
        print("\nCorrect")
    else:
        print("\nSecurity check failed.")
        exit()
print("\nSecurity check passed.")
