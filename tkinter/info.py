from tkinter import *

top = Tk()

top.geometry("400x400")
top.title("INFO")
top.config(background='grey')

name = Label(top,text="Name").place(x=40,y=20)
username = Label(top,text="username").place(x=40,y=60)
password = Label(top,text="password").place(x=40,y=100)

b = Button(top,text="submit",background="grey",activebackground="grey").place(x=170,y=150)

e1=Entry(top,bg='pink',borderwidth=2)
e1.place(x=120,y=20)
e2=Entry(top,bg='pink',borderwidth=2)
e2.place(x=120,y=60)
e3=Entry(top,bg='pink',borderwidth=2)
e3.place(x=120,y=100)

top.mainloop()