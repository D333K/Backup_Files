import sys
from datetime import datetime
import operations

print("Welcome To Backup Files Program:-")
print('-' * 50)
print("\n1- Copy.\n2- Compress\n0- Exit")
print('-' * 50)

try:
    options = int(input("Choose From The Option [1/2]: "))
    
    if options < 0 or options > 2:
        raise ValueError

    elif options == 0:
        sys.exit()

    user_options = "copy" if options == 1 else "compress"

except ValueError:
    print("Please Choose From The Options Available Next Time.\nPress To Continue...")
    sys.exit()

print('-' * 50)
src = input("Source Folder: ").strip()
dst = input("Destination Folder: ").strip()
print('-' * 50)

if user_options == "copy":
    operations.copy_f(src, dst)

elif user_options == "compress":
    operations.compress_f(src, dst)

print("Created By Dark Knight:-")