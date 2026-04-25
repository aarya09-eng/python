from tkinter import *  
from tkinter import messagebox

top = Tk()

top.geometry("400x400")

def fun1():  
    messagebox.showinfo("Hello", "Red Button clicked")  

def fun2():  
    messagebox.showinfo("Hello", "blue Button clicked")  

def fun3():  
    messagebox.showinfo("Hello", "green Button clicked")  

def fun4():  
    messagebox.showinfo("Hello", "yellow Button clicked")  


w1 = Button(top,command=fun1,text = "click red",background="blue",border=5,activebackground="red").place(x=30,y=50)
w2 = Button(top,command=fun2,text="click blue",background="blue",border=5,activebackground="blue").place(x=30,y=100)
w3 = Button(top,command=fun3,text="click green",background="green",border=5,activebackground="green").place(x=30,y=150)
w4 = Button(top,command=fun4,text="click yellow",background="yellow",border=5,activebackground="yellow").place(x=30,y=200)


top.mainloop()