password = input("Enter a password to check: ")
if len(password) < 8:
    print("Password strength: Weak")
else:
    print("Password strength: Good length")