a = input("enter a character: ")
if a.isalpha():
    print("it is an alphabet.")
elif a.isdigit():
    print("it is a number.")
elif len (a)>1:
    print("invalid character.")
else:
    print("it is a special character.")                
    