email = input("Enter your email: ")
if "@" in email:
    index = email.index('@')
    username = email[:index]
    domain = email[index+1:]
    print(f"Your username is {username} and domain name is {domain}")
else:
    print("Enter valid email!")
