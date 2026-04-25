from tkinter import *
from tkinter import messagebox

top = Tk()

top.geometry("400x400")
top.title("calculator")
top.config(bg="#2D033B")
top.config(cursor="hand2")
icon = PhotoImage(file=r"D:\Programming\python_basic\tkinter\image.png")
top.iconphoto(True, icon)



Label(top, text = "enetr the first number  ",bg="#2D033B",fg="#F8F8F8").place(x=30,y=40)
Label(top, text = "enetr the second number  ",bg="#2D033B",fg="#F8F8F8").place(x=30,y=80)

e1 = Entry(top,bg = "#810CA8")
e1.place(x=180,y=40)
e2 = Entry(top,bg = "#810CA8")
e2.place(x=180,y=80)

result = Label(top,text="Result",bg="#00FFD1")
result.place(x=150,y=130)

def add():
    A = int(e1.get())
    B = int(e2.get())
    result.config(text="result = " + str(A+B))

def sub():
    A = int(e1.get())
    B = int(e2.get())
    result.config(text="result = " + str(A-B))

def mul():
    A = int(e1.get())
    B = int(e2.get())
    result.config(text="result = " + str(A*B))

def div():
    A = int(e1.get())
    B = int(e2.get())
    result.config(text="result = " + str(A/B))

menubar = Menu(top)
top.config(menu=menubar)
calc = Menu(menubar,tearoff=0)

menubar = Menu(top)
top.config(menu=menubar)



Button(top, text="Addition",bg = "#C147E9" ,width=12, command=add).place(x=20, y=200)
Button(top, text="Subtraction",bg = "#C147E9", width=12, command=sub).place(x=150, y=200)
Button(top, text="Multiply",bg = "#C147E9", width=12, command=mul).place(x=20, y=250)
Button(top, text="Division",bg = "#C147E9", width=12, command=div).place(x=150, y=250)
top.mainloop()