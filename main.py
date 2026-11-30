accounts = {}
print("===== SECURE EMPLOYEE ACCOUNT SYSTEM =====")
n = int(input("Enter number of accounts to create: "))
for i in range(n):
    print("\n--- Account", i + 1, "---")
    while True:
        username = input("Enter username: ")

        if username == "":
            print("Username cannot be empty.")
        elif username in accounts:
            print("Username already exists. Enter another username.")
        else:
            break
    while True:
        password = input("Enter password: ")
        length_check = len(password) >= 8
        uppercase_check = any(ch.isupper() for ch in password)
        lowercase_check = any(ch.islower() for ch in password)
        digit_check = any(ch.isdigit() for ch in password)
        special_check = any(
            not ch.isalnum() and not ch.isspace()
            for ch in password
        )
        space_check = not any(ch.isspace() for ch in password)

        errors = []

        if not length_check:
            errors.append("Password must contain at least 8 characters.")

        if not uppercase_check:
            errors.append("Password must contain an uppercase alphabet.")

        if not lowercase_check:
            errors.append("Password must contain a lowercase alphabet.")

        if not digit_check:
            errors.append("Password must contain at least one digit.")

        if not special_check:
            errors.append("Password must contain a special character.")

        if not space_check:
            errors.append("Password must not contain any space.")
        if errors:
            print("\nPassword rejected!")

            for error in errors:
                print(error)

            print("\nPlease enter the password again.")
            continue
        confirm_password = input("Confirm password: ")

        if password == confirm_password:
            accounts[username] = password
            print("Account created successfully!")
            break
        else:
            print("Passwords do not match.")
            print("Please enter the password again.")
print("\n===== EMPLOYEE LOGIN =====")

login_success = False

for attempt in range(5):

    username = input("Enter username: ")
    password = input("Enter password: ")
    if username in accounts and accounts[username] == password:
        print("\nLogin successful!")
        print("Welcome", username)
        login_success = True
        break

    else:
        print("Invalid username or password.")

        remaining = 4 - attempt

        if remaining > 0:
            print("Attempts remaining:", remaining)
if not login_success:
    print("\nAccess Denied!")
    print("Maximum login attempts exceeded.")