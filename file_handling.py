'''
    ****FILE HANDLING****

The key function for working with files in Python is the open() function.

The open() function takes two parameters; filename, and mode.

There are four different methods (modes) for opening a file:

"r" - Read - Default value. Opens a file for reading, error if the file does not exist

"a" - Append - Opens a file for appending, creates the file if it does not exist

"w" - Write - Opens a file for writing, creates the file if it does not exist

"x" - Create - Creates the specified file, returns an error if the file exists

In addition you can specify if the file should be handled as binary or text mode

"t" - Text - Default value. Text mode

"b" - Binary - Binary mode (e.g. images)

'''

# creating an file

f = open("file.txt","x")
f.close()

# writing in a file

f = open("file.txt","w")
f.write("this is my first text file\n"
        "hello to everyone!")
f.close()

# reading a file

f = open("file.txt","r")
content = f.read()
print(content)
f.close()

f = open("file.txt","rt")
print(f.read())
f.close()

f = open("file.txt","rt")
print(f.read(6))
f.close()

f = open("file.txt","r")
print(f.readline())
f.close()

f = open("file.txt","r")
for i in f:
    print(i)
f.close()

# writing in a file

f = open("file.txt","w")
f.write("hello everyone\n" 
            "i am writing something new into the file\n"
            "and the old text will be deleted when used write\n")
f.close()

f = open("file.txt","rt")
print(f.read())
f.close()

f = open("file.txt","a")                       # append 
f.write("i ahve appended new text into the file\n" 
        "it would not not overide the previous text in the file")
f.close()

f = open("file.txt","r")
print(f.read())
f.close()

# rename a file

import os 

os.rename("file1.txt","file.txt")
