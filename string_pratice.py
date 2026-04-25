


# print an string

print("Hello world!")

x = "i love coding in python"

print(x)
print("hello\nworld")
print("hello\tworld")
print("i love\ncoding in \tpython")
s = ''' HEFWHFWEF WEFQWKRFNQERFQG
FRWQJEFHQIERHF
WEFQWLJDHFIU3HFHIURF   '''

print(s)

txt = "we are are the well known \"vikings \" of the north"

print(txt)

# indexing in strinng

s = "the following are some of the programs in python"

print(s[6])
print(s[12])
print(s[-5])


# slicing in a string 

s = "the following are some of the programs in python"

print(s[1:5:1])
print(s[:9])
print(s[1])
print(s[::3])
print(s[-3:-9])
print(s[::-1])


# in and not in keyword

s = "the following are some of the programs in python"

print("python" in s)
print("aaray" in s)

print("python" not in s)
print("aarya" not in s)

# Modifying string 

s = "the following are some of the programs in python"

print(s.upper())
print(s.lower())

s = "     the following are some of the programs in python"

print(s.strip())

s = "the following are some of the programs in python"

print(s.replace('o','A'))

text = "one two three four five"
result = text.split(" ", 2)

print(result)

# string concatenation

a = "hello"
b = "world"
c = a + " " + b
print(c)

# string format

age = 19
txt = f"my name is aaraya, my age is {age}"

print(txt)

price = 59
txt = f"the {price:2f} book is very expensive"

print(txt)

'''

    METHODES IN THE STRING

'''

# Method	Description


# capitalize()	Converts the first character to upper case
# casefold()	Converts string into lower case
# center()	Returns a centered string
# count()	Returns the number of times a specified value occurs in a string
# encode()	Returns an encoded version of the string
# endswith()	Returns true if the string ends with the specified value
# expandtabs()	Sets the tab size of the string
# find()	Searches the string for a specified value and returns the position of where it was found
# format()	Formats specified values in a string
# format_map()	Formats specified values in a string
# index()	Searches the string for a specified value and returns the position of where it was found
# isalnum()	Returns True if all characters in the string are alphanumeric
# isalpha()	Returns True if all characters in the string are in the alphabet
# isascii()	Returns True if all characters in the string are ascii characters
# isdecimal()	Returns True if all characters in the string are decimals
# isdigit()	Returns True if all characters in the string are digits
# isidentifier()	Returns True if the string is an identifier
# islower()	Returns True if all characters in the string are lower case
# isnumeric()	Returns True if all characters in the string are numeric
# isprintable()	Returns True if all characters in the string are printable
# isspace()	Returns True if all characters in the string are whitespaces
# istitle()	Returns True if the string follows the rules of a title
# isupper()	Returns True if all characters in the string are upper case
# join()	Joins the elements of an iterable to the end of the string
# ljust()	Returns a left justified version of the string
# lower()	Converts a string into lower case
# lstrip()	Returns a left trim version of the string
# maketrans()	Returns a translation table to be used in translations
# partition()	Returns a tuple where the string is parted into three parts
# replace()	Returns a string where a specified value is replaced with a specified value
# rfind()	Searches the string for a specified value and returns the last position of where it was found
# rindex()	Searches the string for a specified value and returns the last position of where it was found
# rjust()	Returns a right justified version of the string
# rpartition()	Returns a tuple where the string is parted into three parts
# rsplit()	Splits the string at the specified separator, and returns a list
# rstrip()	Returns a right trim version of the string
# split()	Splits the string at the specified separator, and returns a list
# splitlines()	Splits the string at line breaks and returns a list
# startswith()	Returns true if the string starts with the specified value
# strip()	Returns a trimmed version of the string
# swapcase()	Swaps cases, lower case becomes upper case and vice versa
# title()	Converts the first character of each word to upper case
# translate()	Returns a translated string
# upper()	Converts a string into upper case
# zfill()	Fills the string with a specified number of 0 values at the beginning