import hashlib

username = input("Enter Username: ")
password = input("Enter Password: ")

stored_hash = hashlib.sha256(
    "admin123".encode()
).hexdigest()

user_hash = hashlib.sha256(
    password.encode()
).hexdigest()

if username == "admin" and user_hash == stored_hash:
    print("Login Successful")
else:
    print("Login Failed")