#! 1 Reading the file

#file1 = open("file1.txt", "r")
#data = file1.read()                 #-> reading complete file
#data = file1.readline()             #-> reading line by line in string format
#data = file1.readlines()            #-> reading entire file content into single list
#print(data)
#file1.close()

#! 2 creating file and writing file
#file2 = open("file2.txt", "x") #-> it create a new file

#file2 = open("file2.txt", "w")  #-> it is used write the file, if file doesn't exist it will create the new file and
                                # if it exsist means already having data will be rewrite init
#file2.write("aur ghar pe sab log kaise hain")

#* if us want to write a multiple lines in file then we use \n at the end
#file2.write("python\n")
#file2.write("Django\n")
#file2.write("SQL\n")
#file2.close()

#! 3 append : it is used to add the data without deleting or overreding exsisting data

#agar purana data delete nahi karna aur uske end mein naya data add karna hai, toh append use karte hain.
'''
file3 = open("file3.txt", "a")

file3.write("\n Literature scholars believe that early manuscripts lacking in punctuation and spacing were meant to be read aloud")
file3.write("\n Html, css, javascript")
print(file3.tell())  #* --> File pointer batata hai ki file mein current reading ya writing position kahan hai.

print(file3.seek(0)) #* -->File pointer ko kisi doosri position par move karne ke liye seek() use hota hai.
'''

#! exception handling with file
'''
try:
    with open("file3.txt", "r") as file:
        print(file.read())

except FileNotFoundError:
    print("file not found")
'''

#! Binary File Handling
'''
* Images, PDFs aur doosri binary files ke liye binary modes use hote hain.
"rb" → Read binary.
"wb" → Write binary.
"ab" → Append binary.

EXAMPLE:

with open("photo.jpg", "rb") as source:
    data = source.read()

with open("photo_copy.jpg", "wb") as destination:
    destination.write(data)
'''


#! File Handling ka Real-World Example

with open("student.text", "a") as file:
    name = input("enter student name: ")
    file.write(name + "\n")

print("student record: ")

with open("student.tex", "r") as file:
    print(file.read())