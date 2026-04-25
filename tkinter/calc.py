from tkinter import *

top = Tk()
top.title("Calculator")
top.geometry("300x400")
top.config(bg="#1E1E1E")
top.resizable(False, False)

# -------- Display --------
expression = ""

display = Entry(
    top,
    font=("Arial",18),
    bd=0,
    bg="#252526",
    fg="white",
    insertbackground="white",
    justify="right"
)
display.pack(fill="both", ipadx=8, ipady=15, padx=10, pady=10)

# -------- Functions --------
def press(num):
    global expression
    expression += str(num)
    display.delete(0, END)
    display.insert(END, expression)

def equal():
    global expression
    try:
        result = str(eval(expression))
        display.delete(0, END)
        display.insert(END, result)
        expression = result
    except:
        display.delete(0, END)
        display.insert(END, "Error")
        expression = ""

def clear():
    global expression
    expression = ""
    display.delete(0, END)

# -------- Button Style --------
btn = {
    "font":("Arial",12,"bold"),
    "bd":0,
    "width":5,
    "height":2,
    "bg":"#3C3C3C",
    "fg":"white",
    "activebackground":"#505050"
}

op_btn = {
    "font":("Arial",12,"bold"),
    "bd":0,
    "width":5,
    "height":2,
    "bg":"#FF9500",
    "fg":"white"
}

# -------- Buttons Frame --------
frame = Frame(top, bg="#1E1E1E")
frame.pack()

buttons = [
    ('7','8','9','/'),
    ('4','5','6','*'),
    ('1','2','3','-'),
    ('0','.','=','+')
]

for r,row in enumerate(buttons):
    for c,char in enumerate(row):

        if char == "=":
            Button(frame,text=char,command=equal,**op_btn)\
                .grid(row=r,column=c,padx=5,pady=5)

        elif char in "+-*/":
            Button(frame,text=char,
                   command=lambda ch=char: press(ch),
                   **op_btn)\
                .grid(row=r,column=c,padx=5,pady=5)

        else:
            Button(frame,text=char,
                   command=lambda ch=char: press(ch),
                   **btn)\
                .grid(row=r,column=c,padx=5,pady=5)

# Clear button
Button(top,text="Clear",
       command=clear,
       bg="#E53935",
       fg="white",
       font=("Arial",11,"bold"),
       bd=0).pack(fill="x", padx=10, pady=10)

top.mainloop()