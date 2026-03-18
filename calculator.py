from tkinter import *
from tkinter import ttk
import math
import random

expr = ""

# ---------- Functions ----------
def press(value):
    global expr
    expr += str(value)
    display.set(expr)

def clear():
    global expr
    expr = ""
    display.set("")

def backspace():
    global expr
    expr = expr[:-1]
    display.set(expr)

def equal():
    global expr
    try:
        result = str(eval(expr))
        display.set(result)
        history.insert(END, expr + " = " + result + "\n")
        expr = ""
    except:
        display.set("Error")
        expr = ""

# Scientific functions
def rand():
    display.set(random.random())

def sinh():
    display.set(math.sinh(float(display.get())))

def cosh():
    display.set(math.cosh(float(display.get())))

def tan():
    display.set(math.tan(float(display.get())))

def pi():
    press(math.pi)

# ---------- Circular Button ----------
def circle_button(canvas, x, y, r, text, color, command):

    circle = canvas.create_oval(x-r, y-r, x+r, y+r, fill=color, outline="")
    label = canvas.create_text(x, y, text=text, fill="white", font=("Arial",14,"bold"))

    def click(event):
        command()

    canvas.tag_bind(circle,"<Button-1>",click)
    canvas.tag_bind(label,"<Button-1>",click)

# ---------- Main Window ----------
root = Tk()
root.title("Advanced Calculator")
root.geometry("360x600")
root.configure(bg="black")

display = StringVar()

entry = Entry(
    root,
    textvariable=display,
    font=("Arial",28),
    bg="black",
    fg="white",
    bd=0,
    justify="right"
)

entry.pack(fill=X,padx=10,pady=20)

# ---------- Tabs ----------
notebook = ttk.Notebook(root)
notebook.pack(expand=True,fill="both")

# ---------- BASIC TAB ----------
basic = Frame(notebook,bg="black")
notebook.add(basic,text="Basic")

canvas = Canvas(basic,bg="black",highlightthickness=0)
canvas.pack(fill=BOTH,expand=True)

circle_button(canvas,50,60,25,"7","#2b2b2b",lambda:press(7))
circle_button(canvas,120,60,25,"8","#2b2b2b",lambda:press(8))
circle_button(canvas,190,60,25,"9","#2b2b2b",lambda:press(9))
circle_button(canvas,260,60,25,"÷","#ff9500",lambda:press("/"))

circle_button(canvas,50,130,25,"4","#2b2b2b",lambda:press(4))
circle_button(canvas,120,130,25,"5","#2b2b2b",lambda:press(5))
circle_button(canvas,190,130,25,"6","#2b2b2b",lambda:press(6))
circle_button(canvas,260,130,25,"×","#ff9500",lambda:press("*"))

circle_button(canvas,50,200,25,"1","#2b2b2b",lambda:press(1))
circle_button(canvas,120,200,25,"2","#2b2b2b",lambda:press(2))
circle_button(canvas,190,200,25,"3","#2b2b2b",lambda:press(3))
circle_button(canvas,260,200,25,"-","#ff9500",lambda:press("-"))

circle_button(canvas,50,270,25,"0","#2b2b2b",lambda:press(0))
circle_button(canvas,120,270,25,".","#2b2b2b",lambda:press("."))
circle_button(canvas,190,270,25,"C","gray",clear)
circle_button(canvas,260,270,25,"+","#ff9500",lambda:press("+"))

circle_button(canvas,155,340,30,"=","#ff9500",equal)

# ---------- SCIENTIFIC TAB ----------
scientific = Frame(notebook,bg="black")
notebook.add(scientific,text="Scientific")

canvas2 = Canvas(scientific,bg="black",highlightthickness=0)
canvas2.pack(fill=BOTH,expand=True)

# Scientific functions
circle_button(canvas2,40,50,22,"Rand","#1c1c1c",rand)
circle_button(canvas2,100,50,22,"sinh","#1c1c1c",sinh)
circle_button(canvas2,160,50,22,"cosh","#1c1c1c",cosh)
circle_button(canvas2,220,50,22,"tan","#1c1c1c",tan)
circle_button(canvas2,280,50,22,"π","#1c1c1c",pi)
circle_button(canvas2,320,50,22,"X","gray",backspace)

# Numbers
circle_button(canvas2,50,120,25,"7","#2b2b2b",lambda:press(7))
circle_button(canvas2,120,120,25,"8","#2b2b2b",lambda:press(8))
circle_button(canvas2,190,120,25,"9","#2b2b2b",lambda:press(9))
circle_button(canvas2,260,120,25,"÷","#ff9500",lambda:press("/"))

circle_button(canvas2,50,180,25,"4","#2b2b2b",lambda:press(4))
circle_button(canvas2,120,180,25,"5","#2b2b2b",lambda:press(5))
circle_button(canvas2,190,180,25,"6","#2b2b2b",lambda:press(6))
circle_button(canvas2,260,180,25,"×","#ff9500",lambda:press("*"))

circle_button(canvas2,50,240,25,"1","#2b2b2b",lambda:press(1))
circle_button(canvas2,120,240,25,"2","#2b2b2b",lambda:press(2))
circle_button(canvas2,190,240,25,"3","#2b2b2b",lambda:press(3))
circle_button(canvas2,260,240,25,"-","#ff9500",lambda:press("-"))

circle_button(canvas2,50,300,25,"0","#2b2b2b",lambda:press(0))
circle_button(canvas2,120,300,25,".","#2b2b2b",lambda:press("."))
circle_button(canvas2,190,300,25,"C","gray",clear)
circle_button(canvas2,260,300,25,"+","#ff9500",lambda:press("+"))

circle_button(canvas2,160,360,30,"=","#ff9500",equal)

# ---------- HISTORY TAB ----------
history_tab = Frame(notebook,bg="black")
notebook.add(history_tab,text="History")

scroll = Scrollbar(history_tab)
scroll.pack(side=RIGHT,fill=Y)

history = Text(
    history_tab,
    bg="black",
    fg="white",
    font=("Arial",12),
    yscrollcommand=scroll.set
)

history.pack(fill=BOTH,expand=True)
scroll.config(command=history.yview)

root.mainloop()