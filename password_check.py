password = input("Enter a password to check: ")

if len(password) < 8:
  print("Weak: Password is too short (minimum 8 characters).")
elif len(password) < 12:
  print("Medium: Good length, consider making it 12+ characters.")
else:
  print("Strong: Good password length!")
