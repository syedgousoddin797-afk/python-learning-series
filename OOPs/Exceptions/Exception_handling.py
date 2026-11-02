# 1.program

# try:
#     file = open("simple.txt","r")
#     for line in file:
#         print(line)
# except FileNotFoundError:
#     print("You do not have this file")


# 2.program

# try:
#     number = [2,4,6,7]
#     print(number[6])
# except IndexError:
#     print("out of range...")
# except ZeroDivisionError:
#     print("can not divided by zero")
# finally:
#     print("WIN WIN!!")

# 3.program

try:
    user = input("enter the your number: ")
    number = int(user)
    result = 10/number
except (ValueError,ZeroDivisionError):
    print("enter the number that is not to be 0..")
except TypeError:
    print("cannot be perform division with string")

else:
    print("result =", result)