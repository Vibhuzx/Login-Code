# Login Code.py
#Stored user credentials in a list of lists
users = [['Upeksha','12345678'],
               ['Sithil','password123'],
               ['Kanishka','abcdefgh'],
               ['Senuri','abc123'],]

print("==================================================")
print("Welcome to the login system!")
print("==================================================")
print("                                                  ")
print("Please enter your username and password to log in.")
print("                                                  ")

# Input username and password from the user
username = input("Username: ")
password = input("Password: ")

# Check if the entered username and password match any of the stored credentials
authenticated = False
for user in users:
    if username == user[0] and password == user[1]:
        authenticated = True
        break

# Display the result of the login attempt
if authenticated:
    print("                                                  ")
    print("==================================================")
    print("\nLogin successful! Welcome, " + username + "!")
    print("==================================================")
    print("Displaying the main menu...")
else:
    print("                                                  ")
    print("==================================================")
    print("\nLogin failed! Invalid username or password.")
    print("==================================================")

