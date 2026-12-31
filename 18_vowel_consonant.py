char=input("Enter a letter:").lower()
if len(char)!=1 or not char.isalpha():
   print("Invalid input")
elif char in "aeiou":
  print("Vowel")
else:
  print("Consonant")
  
