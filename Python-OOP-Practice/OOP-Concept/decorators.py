# ------------- 🔸 Password And Messages Encryption With Decorators 🔸 -------------

from cryptography.fernet import Fernet

key = Fernet.generate_key()
fernet = Fernet(key)

def encryption_decorator(func):
  def wrapper(name, password, *args, **kwargs):
      if not len(name) >= 3:
        return ("Name must be at least 3 characters long")
      if not name[-3].isdigit():
        return ("Name must end with 3 digits [000,001] etc.")
      if not len(password) >= 8:
        return ("Password must be at least 8 characters long")

      password = fernet.encrypt(password.encode())
      encrypted_args = tuple(fernet.encrypt(str(arg).encode()) for arg in args)
      return func(name, password, *encrypted_args, **kwargs)
  return wrapper



@encryption_decorator
def login(names, password, *message):
  return f"✅ Logged in as {names} \n\n Encrypted password: {password} \n\n And message is :   {message}"

print(login("Shayan000", "shayankhan", "ashdaskjdhakj"))



             # ------------- 🔸 Login Attempts Decorator 🔸 -------------


attempts = {}

# Decorator
def login_attempts_checker(func):
    def wrapper(username, password):
        if username not in attempts:
            attempts[username] = 0

        if attempts[username] >= 3:
            return f"🚫 Too many failed attempts for {username}"

        if password == "abc":
            return func(username, password)
        else:
            attempts[username] += 1
            return f"❌ Incorrect password. Attempt #{attempts[username]}"
    return wrapper

# Decorated function
@login_attempts_checker
def login(username, password):
    return f"✅ Login successful for {username}"


print(login("shayan", "wrong"))
print(login("shayan", "wrong"))
print(login("shayan", "wrong"))
# print(login("shayan", "abc"))
