name = input("enetr the name of student = ")
roll = int(input("enetr the roll of student = "))
id = int(input("enetr the id.no of student = "))

english = int(input("enetr marks for english = "))
hindi = int(input("enetr marks for hindi = "))
marathi = int(input("enetr the marks for marathi = "))
science = int(input("enetr the marks for science = "))
maths = int(input("enetr the marks for maths = "))

total = english+hindi+marathi+science+maths
percentage = (total/500)*100

print("\n*-----STUDENT DETAILS-------*")
print("Name = ",name)
print("Roll no = ",roll)
print("Student id = ",id)
print("total marks  = ",total)
print("percentage = ",percentage)